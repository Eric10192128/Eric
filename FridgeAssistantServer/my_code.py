from flask import Flask, request, render_template

app = Flask(__name__)

# http://127.0.0.1:5000/login?loginname=123&pwd=123
@app.route('/login')
def login():
    # 接收参数
    loginname = request.args.get('loginname')
    pwd = request.args.get('pwd')
    print(loginname, pwd)
    return "登录"


@app.route('/yyy')
def hello_world():
    return 'Hello World!'


if __name__ == '__main__':
    app.run()
