import uuid
from flask import Blueprint, request, render_template, jsonify, session
from utils import dbhelper

# 蓝图对象
bp = Blueprint('login', __name__)


@bp.route('/login')
def login():
    # 接收参数
    loginname = request.args.get('loginname')
    pwd = request.args.get('password')

    # 获取所有查询参数
    # params = request.args.to_dict()
    # print(f"所有参数: {params}")

    # 执行sql语句
    sql = "select * from user where login_name=%s and login_pwd=%s"
    result = dbhelper.get_db_one(sql, (loginname, pwd))
    # 从数据库中查询用户
    if result:
        user_name = result['user_name']
        uid = result['id']
        # 登录成功，将用户信息存储到session中
        session['user_info'] = {'id': uid}

        return jsonify({'code': 200, 'data': {'status': 200, 'msg': "Login successful", 'data': {'user_name': user_name}}})
    else:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': "Login failed, incorrect user or password."}})


@bp.route('/register', methods=['POST'])
def register():
    # 接收参数
    json_data = request.get_json()
    username = json_data.get('userName')
    loginname = json_data.get('mailAddress')
    loginpwd = json_data.get('password')
    # 执行sql语句
    # 查找是否存在相同的用户名
    sql = "select * from user where login_name=%s"
    result = dbhelper.get_db_one(sql, (loginname,))
    if result:
        return jsonify({'code': 200, 'message': "The username already exists", 'data': {'status': 201, 'msg': "The username already exists"}})

    # 创建一个UUID（基于随机数生成的唯一标识符）
    uuid_val = uuid.uuid4()
    sql = "insert into user(id,user_name,login_name,login_pwd) values(%s,%s,%s,%s)"
    try:
        dbhelper.get_db_one(sql, (uuid_val, username, loginname, loginpwd))
        return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'registered successfully'}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Registration failed' + str(e)}})
