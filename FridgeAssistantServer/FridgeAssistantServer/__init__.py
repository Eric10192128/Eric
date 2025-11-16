from flask import Flask, request, session, jsonify

from flask_cors import CORS


def auth():
    #  print("拦截器")
    if request.path == '/login' or request.path == '/register' or request.path == '/upload':
        # 登录页面不拦截
        return None

    user_info = session.get('user_info')
    if user_info:
        return None
    else:
        return jsonify({'code': 401, 'message': '未登录'})


def create_app():
    app = Flask(__name__)

    # 设置session密钥
    app.secret_key = 'FridgeAssistantServer'
    app.config['UPLOAD_FOLDER'] = 'uploads'  # 在这里配置上传路径
    # 允许所有源跨域（生产环境建议指定具体源，如 origins="http://localhost:8080"）
    CORS(
        app,
        supports_credentials=True,  # 允许跨域携带cookie
        origins=["http://106.15.251.202:8001", "http://127.0.0.1:8002"]
        # origins="http://localhost:8002"  # 替换为实际前端地址
    )

    # 注册蓝图
    from .views import login, fridge, file
    app.register_blueprint(login.bp)
    app.register_blueprint(fridge.bp)
    app.register_blueprint(file.bp)

    # 注册拦截器
    app.before_request(auth)
    return app
