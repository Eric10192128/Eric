import uuid
from flask import Blueprint, request, jsonify, current_app, Response
from utils import dbhelper
import os
from datetime import datetime
import mimetypes

# 蓝图对象
bp = Blueprint('file', __name__)

# 配置允许上传的文件类型
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg'}


# 配置最大文件大小 (16MB)
# app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024


def allowed_file(filename):
    """检查文件是否为允许的类型"""
    return '.' in filename and \
        filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def is_safe_path(path):
    """验证路径安全性，防止路径遍历攻击"""
    ALLOWED_FILE_DIR = current_app.config['UPLOAD_FOLDER']
    resolved_path = os.path.abspath(os.path.join(ALLOWED_FILE_DIR, path))
    return resolved_path.startswith(resolved_path)


def file_stream_generator(file_path, chunk_size=4096):
    """文件流生成器，以迭代方式返回文件内容"""
    with open(file_path, 'rb') as f:
        while True:
            chunk = f.read(chunk_size)
            if not chunk:
                break  # 读取完毕
            yield chunk


@bp.route('/upload', methods=['POST'])
def upload_file():
    """文件上传接口"""
    # 检查是否有文件被上传
    if 'file' not in request.files:
        return jsonify({
            'status': 400,
            'msg': 'No file section',
            'data': None
        }), 400
    print(current_app.config['UPLOAD_FOLDER'])
    UPLOAD_FOLDER = current_app.config['UPLOAD_FOLDER']
    # current_app.config['UPLOAD_FOLDER']

    # 确保上传文件夹存在
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)

    file = request.files['file']

    # 检查文件名是否为空
    if file.filename == '':
        return jsonify({
            'status': 400,
            'msg': '未选择文件',
            'data': None
        }), 400

    # 检查文件类型是否允许
    if file and allowed_file(file.filename):
        try:
            # 获取文件扩展名
            file_ext = os.path.splitext(file.filename)[1]

            # 生成唯一文件名，避免覆盖
            timestamp = datetime.now().strftime('%Y%m%d%H%M%S')
            unique_filename = f"{timestamp}_{os.urandom(8).hex()}{file_ext}"

            # 保存文件的路径
            filepath = os.path.join(UPLOAD_FOLDER, unique_filename)

            # 保存文件
            file.save(filepath)

            # 创建一个UUID（基于随机数生成的唯一标识符）
            uuid_val = uuid.uuid4()

            # 获取文件信息
            # file_info = {
            #     'original_filename': file.filename,
            #     'saved_filename': unique_filename,
            #     'file_path': filepath,
            #     'file_size': os.path.getsize(filepath),  # 字节数
            #     'file_extension': file_ext,
            #     'content_type': file.content_type,
            #     'upload_time': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            # }
            # 保存到数据库

            sql = """
            INSERT INTO file_info (
                id, original_filename, saved_filename, file_path, file_size, file_extension, content_type
                    ) VALUES (%s,%s,%s,%s,%s,%s,%s)
            """
            params = (
                uuid_val,
                file.filename,
                unique_filename,
                filepath,
                os.path.getsize(filepath),
                file_ext,
                file.content_type
            )
            try:
                dbhelper.get_db_one(sql, params)
            except Exception as e:
                return jsonify({
                    'status': 500,
                    'msg': f'Database insert failed: {str(e)}',
                    'data': None
                }), 500

            # 返回成功响应和文件信息
            return jsonify({
                'status': 200,
                'msg': '文件上传成功',
                'fileid': uuid_val,
                'data': None
            }), 200

        except Exception as e:
            return jsonify({
                'status': 500,
                'msg': f'File upload failed: {str(e)}',
                'data': None
            }), 500
    else:
        # 不允许的文件类型
        allowed_extensions_str = ', '.join(ALLOWED_EXTENSIONS)
        return jsonify({
            'status': 400,
            'msg': f'Not allowed file type. Permitted types: {allowed_extensions_str}',
            'data': None
        }), 400


@bp.route('/api/file-stream')
def get_file_stream():
    """返回文件流的接口"""

    id = request.args.get('id')

    # 从数据库查询文件路径
    sql = """
    SELECT file_path FROM file_info WHERE id = %s
    """
    params = (id,)
    try:
        result = dbhelper.get_db_one(sql, params)
        if not result:
            return jsonify({
                'status': 'error',
                'message': f'File ID does not exist'
            }), 404
        file_path_url = result['file_path']
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Database query failed: {str(e)}'
        }), 500

    file_path = os.path.basename(file_path_url)  # "20250928213803_a34d18e36b9b5c0d.png"  # request.args.get('path', '').strip()

    # 验证路径是否为空
    if not file_path:
        return jsonify({
            'status': 'error',
            'message': '请提供文件路径参数'
        }), 400

    # 安全路径验证
    if not is_safe_path(file_path):
        return jsonify({
            'status': 'error',
            'message': f'路径不允许访问（安全限制）'
        }), 403

    # 构建完整文件路径
    ALLOWED_FILE_DIR = current_app.config['UPLOAD_FOLDER']
    full_path = os.path.join(ALLOWED_FILE_DIR, file_path)

    # 验证文件是否存在且为文件
    if not os.path.exists(full_path):
        return jsonify({
            'status': 'error',
            'message': '文件不存在'
        }), 404

    if not os.path.isfile(full_path):
        return jsonify({
            'status': 'error',
            'message': '指定路径不是文件'
        }), 400

    # 获取文件MIME类型
    mime_type, _ = mimetypes.guess_type(full_path)
    if not mime_type:
        mime_type = 'application/octet-stream'  # 默认二进制流

    # 获取文件名（用于下载时的默认名称）
    file_name = os.path.basename(full_path)

    # 创建响应对象，以文件流生成器作为响应体
    response = Response(
        file_stream_generator(full_path),
        mimetype=mime_type
    )

    # 设置响应头，指定文件名和下载方式
    # response.headers['Content-Disposition'] = f'attachment; filename="{file_name}"'
    # 修改后（内联显示）：
    response.headers['Content-Disposition'] = f'inline; filename="{file_name}"'

    # 设置内容长度（可选，但有助于浏览器显示进度）
    response.headers['Content-Length'] = str(os.path.getsize(full_path))

    return response
# 处理文件过大的错误
# @bp.errorhandler(413)
# def request_entity_too_large(error):
#     return jsonify({
#         'status': 413,
#         'msg': f'文件过大。最大允许大小: {app.config["MAX_CONTENT_LENGTH"] / (1024 * 1024)} MB',
#         'data': None
#     }), 413
