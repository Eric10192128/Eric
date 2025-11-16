from flask import Flask, request

app = Flask(__name__)


# http://127.0.0.1:5000/login?loginname=123&pwd=123
@app.route('/login')
def login():
    # 接收参数
    loginname = request.args.get('loginname')
    pwd = request.args.get('pwd')
    import pymysql
    # 连接数据库
    db = pymysql.connect(host='localhost', user='root', password='123456', db='fridgeassistant')
    # 游标
    cursor = db.cursor()

    # 执行sql语句
    sql = "select * from user where login_name=%s and login_pwd=%s"
    cursor.execute(sql, (loginname, pwd))
    result = cursor.fetchone()
    # 提交事务
    db.commit()
    # 关闭游标
    cursor.close()
    # 关闭连接
    db.close()
    if result:
        return "登录成功"
    else:
        return "登录失败"

    # print(loginname, pwd)
    # return "登录"


if __name__ == '__main__':
    app.run()
