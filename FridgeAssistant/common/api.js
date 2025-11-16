const {
	http
} = uni.$u
// 获取菜单
export const fetchMenu = (params, config = {}) => http.post('/ebapi/public_api/index', params, config)

// 登录
export const login = (params) => http.get('/login', {
	params: params
})

// 注册 
export const register = (data) => http.post('/register', data)

// 添加冰箱 
export const addfridge = (data) => http.post('/fridge-add', data)

// 冰箱列表
export const listfridge = (params) => http.get('/fridge-list', {
	params: params
})

// 删除冰箱
export const deletefridge = (data) => http.post('/fridge-delete', data)

//添加冰箱层级 
export const addfridgelayer = (data) => http.post('/fridgelayer-add', data)

//删除冰箱层级
export const delfridgelayer = (params) => http.get('/fridgelayer-delete', {
	params: params
})

//冰箱层级列表  
export const listfridgelayer = (params) => http.get('/fridgelayer-list', {
	params: params
})

//分类列表
export const listcategory = (params) => http.get('/category-list', {
	params: params
})

//根据冰箱获取层数
export const listlayernumber = (params) => http.get('/layernumber-list', {
	params: params
})

//添加食物
export const addfood = (data) => http.post('/food-add', data)

//食物分类数量 /category-listbyid
export const listcategorybyid = (params) => http.get('/category-listbyid', {
	params: params
})

//food-list
export const listfood = (data) => http.post('/food-list', data)


//预警食物,默认1天
export const listexpired = (params) => http.get('/expired-list', {
	params: params
})

//根据冰箱id获取预警信息
export const listexpiredbyfridgeid = (data) => http.post('/expired-listbyfridgeid', data)

//根据食物id数组出货 /food-delete
export const fooddelete = (data) => http.post('/food-delete', data)


//上传图片
export const upload = (data) => {
	return http.post('/upload', data, {
		headers: {
			'Content-Type': 'multipart/form-data', // 文件上传需指定该类型
		},
		timeout: 30000, // 超时时间（如30秒，可按需调整）
	}).catch(error => {
		console.error('图片上传失败：', error);
		throw new Error('上传异常，请重试'); // 抛出错误供调用方处理
	});
};