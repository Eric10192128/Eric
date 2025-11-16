import pymysql
from dbutils.pooled_db import PooledDB
from pymysql import cursors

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


def get_db_one(sql, params):
    conn = pool.connection()
    cursor = conn.cursor(cursor=cursors.DictCursor)
    cursor.execute(sql, params)
    result = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()  # 不是关闭连接池，将此链接放回连接池
    return result


def get_db_all(sql, params):
    conn = pool.connection()
    cursor = conn.cursor(cursor=cursors.DictCursor)
    cursor.execute(sql, params)
    result = cursor.fetchall()
    conn.commit()
    cursor.close()
    conn.close()  # 不是关闭连接池，将此链接放回连接池
    return result
