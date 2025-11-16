import uuid
from flask import Blueprint, request, render_template, jsonify, session
from utils import dbhelper

# 蓝图对象
bp = Blueprint('fridge', __name__)


# 添加冰箱
@bp.route('/fridge-add', methods=['POST'])
def fridge_add():
    # 接收参数
    json_data = request.get_json()
    fridge_name = json_data.get('name')
    # 获取缓存的用户信息
    user_info = session.get('user_info')
    uid = user_info.get("id")

    # 执行sql语句
    # 判断是否存在名称
    sql = "select * from fridgelist where name=%s and uid=%s and is_deleted=0"
    try:
        result = dbhelper.get_db_one(sql, (fridge_name, uid))
        if result:
            return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Add failed, name already exists'}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Add failed,' + str(e)}})

    # 创建一个UUID（基于随机数生成的唯一标识符）
    uuid_val = uuid.uuid4()
    sql = "insert into fridgelist(id,name,uid) values(%s,%s,%s)"
    try:
        dbhelper.get_db_one(sql, (uuid_val, fridge_name, uid))
        return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Added successfully'}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Add failed' + str(e)}})


# 冰箱列表
@bp.route('/fridge-list', methods=['GET'])
def fridge_list():
    # 获取缓存的用户信息
    user_info = session.get('user_info')
    uid = user_info.get("id")
    # 执行sql语句
    sql = "select id,name from fridgelist where uid=%s and is_deleted=0 order by create_time"
    try:
        result = dbhelper.get_db_all(sql, (uid,))
        if result:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': result}})
        else:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': []}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'List failed,' + str(e)}})


@bp.route('/fridge-delete', methods=['POST'])
def fridge_delete():
    # 接收参数
    json_data = request.get_json()
    fridge_id = json_data.get('id')
    # 获取缓存的用户信息
    user_info = session.get('user_info')
    uid = user_info.get("id")
    # 执行sql语句
    sql = "update fridgelist set is_deleted=1 where id=%s and uid=%s"
    try:
        dbhelper.get_db_one(sql, (fridge_id, uid))
        return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Deleted successfully'}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Delete failed,' + str(e)}})


# 添加冰箱层级
@bp.route('/fridgelayer-add', methods=['POST'])
def fridgelayer_add():
    # 接收参数
    json_data = request.get_json()
    fridge_id = json_data.get('fridgeid')
    layer_name = json_data.get('layer')
    category = json_data.get('category')
    # 执行sql语句
    # 判断是否存在名称
    sql = "select * from fridge_layer where layer_number=%s and fridge_id=%s and is_deleted=0"

    try:
        result = dbhelper.get_db_one(sql, (layer_name, fridge_id))
        if result:
            return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Add failed, layer No already exists'}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Add failed,' + str(e)}})

    uuid_val = uuid.uuid4()
    sql = "insert into fridge_layer(id,layer_number,category,fridge_id) values(%s,%s,%s,%s)"
    try:
        dbhelper.get_db_one(sql, (uuid_val, layer_name, category, fridge_id))
        return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Added successfully'}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Add failed' + str(e)}})


@bp.route('/fridgelayer-list', methods=['GET'])
def fridgelayer_list():
    fridge_id = request.args.get('fridgeid')
    # 执行sql语句
    sql = "select id,layer_number as no,category as leibie from fridge_layer where fridge_id=%s and is_deleted=0 order by layer_number"
    try:
        result = dbhelper.get_db_all(sql, fridge_id)
        if result:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': result}})
        else:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': []}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'List failed,' + str(e)}})


@bp.route('/fridgelayer-delete', methods=['GET'])
def fridgelayer_delete():
    # 接收参数
    layer_id = request.args.get('id')

    # 执行sql语句
    sql = "update fridge_layer set is_deleted=1 where id=%s"
    try:
        dbhelper.get_db_one(sql, layer_id)
        return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Deleted successfully'}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Delete failed,' + str(e)}})


# 分类列表
@bp.route('/category-list', methods=['GET'])
def category_list():
    # 执行sql语句
    sql = "select name from category order by orderNo"
    try:
        result = dbhelper.get_db_all(sql, ())
        if result:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': result}})
        else:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': []}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'List failed,' + str(e)}})


# 根据冰箱查询分类
@bp.route('/layernumber-list', methods=['GET'])
def layernumber_list():
    # 接收参数
    fridge_id = request.args.get('fridgeid')
    # 执行sql语句
    sql = "select layer_number as name,layer_number as value from fridge_layer where fridge_id=%s and is_deleted=0 order by layer_number;"
    try:
        result = dbhelper.get_db_all(sql, fridge_id)
        return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'List successfully', 'data': result}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'List failed,' + str(e)}})


@bp.route('/food-add', methods=['POST'])
def food_add():
    # 接收参数
    json_data = request.get_json()
    fridge_id = json_data.get('fridgeid')
    name = json_data.get('name')
    category = json_data.get('category')
    layer_number = json_data.get('chamber')
    weight = json_data.get('weight')
    expiredays = json_data.get('expireDays')
    fileid = json_data.get('fileid')

    # 执行sql语句
    uuid_val = uuid.uuid4()
    sql = "insert into fridge_food(id,fridge_id,category,layer_number,name,weight,expiredays,file_id) values(%s,%s,%s,%s,%s,%s,%s,%s)"
    try:
        dbhelper.get_db_one(sql, (uuid_val, fridge_id, category, layer_number, name, weight, expiredays, fileid))
        return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Added successfully'}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Add failed,' + str(e)}})


# 食物分类数量
@bp.route('/category-listbyid', methods=['GET'])
def foodcategory_list():
    fridge_id = request.args.get('''fridgeid''')
    # 执行sql语句
    sql = """ 
    select b.orderNo,a.category as name,count(1) as count from fridge_food  a
    inner join category b  on a.category=b.`name`
    where fridge_id=%s and  a.is_deleted=0
    group by a.category,b.orderNo   order by b.orderNo 
    """
    try:
        result = dbhelper.get_db_all(sql, fridge_id)
        if result:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': result}})
        else:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': []}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'List failed,' + str(e)}})


# 食物列表
@bp.route('/food-list', methods=['POST'])
def food_list():
    json_data = request.get_json()
    fridge_id = json_data.get('fridgeid')
    name = json_data.get('name')
    category = json_data.get('category')
    # 执行sql语句

    # 先根据食物名称和食物分类查询冰箱层数
    # 初始化 SQL 片段和参数列表
    sql_parts = [
        """SELECT a.layer_number as layer,b.category FROM fridge_food a
           inner join fridge_layer b on a.fridge_id=b.fridge_id and a.layer_number=b.layer_number and b.is_deleted=0
           WHERE a.fridge_id = %s AND a.is_deleted = 0"""
    ]
    params = [fridge_id]  # 先加入必选参数 fridge_id

    # 处理 name 可选条件
    if name:
        sql_parts.append("AND a.name LIKE %s")
        params.append(f"%{name}%")  # 拼接模糊查询的通配符

    # 处理 category 可选条件
    if category:
        sql_parts.append("AND a.category LIKE %s")
        params.append(f"%{category}%")  # 拼接模糊查询的通配符

    # 加入分组条件
    sql_parts.append("GROUP BY a.layer_number,b.category order by b.layer_number")

    # 拼接完整 SQL 语句
    sql = " ".join(sql_parts)

    try:
        result = dbhelper.get_db_all(sql, params=params)
        if result:
            # 循环层数获取食物
            for item in result:
                layer = item['layer']
                # 构建查询食物的 SQL 语句
                sql_food = ["""
                SELECT id, name, category, layer_number, weight, expiredays, file_id
                FROM fridge_food
                WHERE fridge_id = %s AND layer_number = %s AND is_deleted = 0"""
                            ]
                params_food = [fridge_id, layer]

                # 处理 name 可选条件
                if name:
                    sql_food.append("AND name LIKE %s")
                    params_food.append(f"%{name}%")  # 拼接模糊查询的通配符

                # 处理 category 可选条件
                if category:
                    sql_food.append("AND category = %s")
                    params_food.append(category)  # 直接添加 category 而不是通配符

                    # 加入分组条件
                sql_food.append(" order by create_time")

                # 执行查询食物的 SQL 语句
                # 拼接完整 SQL 语句
                sql = " ".join(sql_food)
                food_result = dbhelper.get_db_all(sql, params_food)
                if food_result:
                    item['foods'] = food_result
                else:
                    item['foods'] = []
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': result}})
        else:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': []}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'List failed,' + str(e)}})


# 查询食物过期列表
@bp.route('/expired-list', methods=['GET'])
def expired_list():
    # 预警天数
    warning_days = request.args.get('''warningdays''')
    if warning_days is None:
        warning_days = 2

        # 获取缓存的用户信息
    user_info = session.get('user_info')
    uid = user_info.get("id")

    # 执行sql语句
    sql = """
             select  a.id,b.`name` as fridgename,a.layer_number as layer, a.name,file_id,expiredays-DATEDIFF(CURDATE(),a.create_time) as expiredays
             from  fridge_food a
             inner join fridgelist b  on a.fridge_id=b.id
             where  a.is_deleted=0 and b.is_deleted=0 and  b.uid=%s  and expiredays-DATEDIFF(CURDATE(),a.create_time) < %s  order by  expiredays 
    """
    try:
        result = dbhelper.get_db_all(sql, (uid, warning_days))
        if result:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': result}})
        else:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': []}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'List failed,' + str(e)}})


# 根据冰箱id查询食物过期列表
@bp.route('/expired-listbyfridgeid', methods=['POST'])
def expired_listbyfridgeid():
    # 预警天数
    json_data = request.get_json()
    fridge_id = json_data.get('fridgeid')
    name = json_data.get('name')

    # 执行sql语句
    sql_parts = ["""
             select  a.id,b.`name` as fridgename,a.layer_number as layer, a.name,a.weight,file_id,expiredays-DATEDIFF(CURDATE(),a.create_time) as expiredays
             from  fridge_food a
             inner join fridgelist b  on a.fridge_id=b.id
             where  a.is_deleted=0 and b.is_deleted=0 and a.fridge_id= %s 
    """
                 ]
    params = [fridge_id]
    # 处理 name 可选条件
    if name:
        sql_parts.append("AND a.name LIKE %s")
        params.append(f"%{name}%")  # 拼接模糊查询的通配符

    # 加入分组条件
    sql_parts.append("order by expiredays")

    # 拼接完整 SQL 语句
    sql = " ".join(sql_parts)
    try:
        result = dbhelper.get_db_all(sql, params)
        if result:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': result}})
        else:
            return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Listed successfully', 'data': []}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'List failed,' + str(e)}})


# 根据食物id数组 出货
@bp.route('/food-delete', methods=['POST'])
def food_delete():
    json_data = request.get_json()
    food_id_list = json_data.get('foodidlist')

    # 处理空列表（可选，避免无效查询）
    if not food_id_list:
        return jsonify({"code": 400, "message": "foodidlist is null"})

    # 动态生成 IN 子句的占位符（如列表有2个元素，生成 "%s, %s"）
    placeholders = ', '.join(['%s'] * len(food_id_list))

    # 执行sql语句
    sql = f"update fridge_food set is_deleted=1,update_time=NOW() where id in ({placeholders})"
    try:
        dbhelper.get_db_one(sql, food_id_list)
        return jsonify({'code': 200, 'data': {'status': 200, 'msg': 'Operation successfully'}})
    except Exception as e:
        return jsonify({'code': 200, 'data': {'status': 201, 'msg': 'Operation failed,' + str(e)}})
