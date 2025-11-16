import pymysql
from flask import Flask, request
from dbutils.pooled_db import PooledDB

app = Flask(__name__)

# 数据库连接池
pool = PooledDB(
    pymysql,
    host='localhost',
    user='root',
    password='123456',
    db='fridgeassistant',
    port=3306,
    maxconnections=10,  # 最大连接数
    mincached=2,  # 最小缓存连接数
    maxcached=5,  # 最大缓存连接数
    maxshared=3,  # 最大共享连接数
    blocking=True,  # 连接池是否阻塞等待。True，等待；False，不等待然后报错
    maxusage=None,
    setsession=[],
    ping=0
)


def get_db(sql, params):
    conn = pool.connection()
    cursor = conn.cursor()
    cursor.execute(sql, params)
    result = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()  # 不是关闭连接池，将此链接放回连接池
    return result


# http://127.0.0.1:5000/login?loginname=123&pwd=123
@app.route('/login')
def login():
    # 接收参数
    loginname = request.args.get('loginname')
    pwd = request.args.get('pwd')
    # 执行sql语句
    sql = "select * from user where login_name=%s and login_pwd=%s"
    result = get_db(sql, (loginname, pwd))

    if result:
        return "登录成功"
    else:
        return "登录失败"

    # print(loginname, pwd)
    # return "登录"


if __name__ == '__main__':
    app.run()
