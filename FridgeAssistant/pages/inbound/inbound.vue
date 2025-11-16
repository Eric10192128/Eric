<template>
	<view class="fridge-form-page">
		<!-- 页面标题 -->
		<!-- <view class="page-title">Eric's Fridge</view> -->

		<!-- 表单容器：绑定数据与验证规则 -->
		<u-form :model="form" ref="form" :rules="rules">
			<!-- 冰箱选择（下拉选择器） -->
			<u-text text="1. Select fridge" style="padding-top: 20rpx;"></u-text>
			<u-form-item labelWidth="0" label="" prop="fridge" borderBottom @click="showFridge = true;" ref="item1">
				<u--input v-model="form.fridge" disabled disabledColor="#ffffff"
					placeholder="Please choose a refrigerator" border="none"></u--input>
				<u-icon slot="right" name="arrow-right"></u-icon>
			</u-form-item>
			<u-action-sheet :show="showFridge" :actions="fridgeList" title="Please choose a refrigerator" description=""
				@close="showFridge = false" @select="fridgeSelect">
			</u-action-sheet>
			<!-- 2. 输入名称 -->
			<view style="margin-top:20rpx;"><u-text text="2. Input name"></u-text></view>
			<u-form-item prop="name" label-width="0" class="form-item">
				<u-input v-model="form.name" placeholder="name" class="input-with-suffix" />
			</u-form-item>
			<!-- 3. 类别选择（标签组） -->
			<u-text text="3. select category"></u-text>
			<view class="category-tabs">
				<u-form-item labelWidth="0" label="" prop="category">
					<tag-with-badge :radios="categoryList" :type='primary'
						@radioClick="radioCategoryClick"></tag-with-badge>
				</u-form-item>
			</view>
			<!-- 4. 舱室选择（标签组） -->
			<u-text text="4. select chamber"></u-text>
			<view class="category-tabs">
				<u-form-item labelWidth="0" label="" prop="chamber">
					<tag-with-badge :radios="layernumberList" :type='primary'
						@radioClick="radioNumberClick"></tag-with-badge>
				</u-form-item>
			</view>
			<!-- 5. 重量选择（标签组） -->
			<view style="margin-top:20rpx;"><u-text text="5. weight (unit: gram)"></u-text></view>
			<u-form-item label="" label-width="0" prop="weight" class="form-item">
				<u-input v-model="form.weight" placeholder="weight" type="number" class="input-with-suffix" />
			</u-form-item>

			<!-- 6. 过期天数（滑块） -->
			<u-text :text="`6. Expire Duration (days)：${form.expireDays}`"></u-text>
			<u-slider v-model="form.expireDays" :showValue="true" :min="1" :max="60" active-color="#409eff" />
			<view style="margin-top:20rpx;"><u-text text="7. Please upload picture"></u-text></view>
			<u-form-item label="" label-width="0" prop="fileid" class="form-item">
				<u-upload :fileList="fileList3" @afterRead="afterRead" @delete="deletePic" name="3" multiple
					:maxCount="1" :previewFullImage="true"></u-upload>
			</u-form-item>
			<!-- 底部操作按钮 -->
			<view class="btn-group">
				<u-button type="primary" size="large" @click="handleInbound">INBOUND</u-button>
				<u-button type="default" style="background-color: #f0f0f0;" size="large"
					@click="handleCancel">RESET</u-button>
			</view>
		</u-form>
		<!-- 引入封装的底部导航栏 -->
		<fridge-tab-bar :currentTab="currentTab"></fridge-tab-bar>

	</view>
</template>

<script>
	import config from '@/common/config'
	// 引入封装的底部导航组件
	import FridgeTabBar from '../../components/FridgeTabBar.vue'
	import TagWithBadge from '../../components/TagWithBadge.vue'
	import {
		listfridge,
		listcategory,
		listlayernumber,
		addfood,
		upload
	} from '../../common/api.js'
	export default {
		components: {
			FridgeTabBar,
			TagWithBadge
		},
		data() {
			return {
				currentTab: "Inbound",
				primary: "primary",
				showFridge: false,
				fridgeid: "",
				// 表单数据
				form: {
					name: '', // 物品名称
					category: '', // 默认选中“fish”
					chamber: 0, // 默认选中“1号舱室”
					weight: "200", // 默认选中“200克”
					expireDays: 5, // 默认过期天数“5”
					fridge: '', // 默认选中“Fridge1”
					fileid: '', //文件ID
				},
				// 重置表单数据
				resetform: {
					name: '', // 物品名称
					category: '', // 默认选中“fish”
					chamber: "", // 默认选中“1号舱室”
					weight: "200", // 默认选中“200克”
					expireDays: 5, // 默认过期天数“5”
					fridge: '', // 默认选中“Fridge1”
					fileid: '', //文件ID
				},
				// 表单验证规则（可根据需求添加）
				rules: {
					fridge: [{
						required: true,
						message: 'Please choose a refrigerator',
						trigger: 'blur'
					}],
					name: [{
						required: true,
						message: 'Please fill in the name format',
						trigger: 'blur'
					}],
					category: [{
						required: true,
						message: 'Please fill in the category format',
						trigger: 'blur'
					}],
					chamber: [{
						required: true,
						message: 'Please fill in the chamber format',
						trigger: 'blur'
					}],
					weight: [{
						required: true,
						message: 'Please fill in the name format',
						trigger: 'blur'
					}],
					fileid: [{
						required: true,
						message: 'Please upload pictures',
						trigger: 'blur'
					}]
				},
				// 类别选项
				categoryList: [],
				//层级选项
				layernumberList: [],
				// 重量选项
				weightList: ['200', '300', '400', '500', '600', 'other'],
				// 冰箱下拉选项
				fridgeList: [],
				//图片预览
				fileList3: []
			};
		},
		methods: {
			//获取分类列表
			getListCategory() {
				var that = this;
				listcategory().then(res => {
					if (res.status == 200) {
						that.categoryList = res.data;
						//默认绑定最后一个
						// if (res.data.length > 0) {
						// 	that.userInfo.fridge = res.data[res.data.length - 1].name;
						// 	that.fridgeForm.fridgeid = res.data[res.data.length - 1].id;
						// 	that.listFridgeLayer();
						// }
					} else {
						uni.$u.toast(res.msg);
					}
				}).catch(err => {})
			},
			//选择分类
			radioCategoryClick(obj) {
				this.form.category = obj.name;
				this.categoryList.forEach((item, index) => {
					this.$set(item, 'checked', item.name === obj.name);
				});
				this.$refs.form.validate();
			},
			//冰箱列表
			listFridge() {
				var that = this;
				listfridge().then(res => {
					if (res.status == 200) {
						that.fridgeList = res.data;
						//默认绑定最后一个
						if (res.data.length > 0) {
							that.form.fridge = res.data[res.data.length - 1].name;
							that.fridgeid = res.data[res.data.length - 1].id;
							that.listlayerNumber(); //获取冰箱对应的层级
						}
					} else {
						uni.$u.toast(res.msg);
					}
				}).catch(err => {})
			},
			//选择冰箱
			fridgeSelect(e) {
				this.form.fridge = e.name;
				this.fridgeid = e.id;
				this.listlayerNumber();
			},
			listlayerNumber() {
				var that = this;
				listlayernumber({
					fridgeid: that.fridgeid
				}).then(res => {
					if (res.status == 200) {
						that.form.chamber = ""; //先清空原绑定的值
						that.layernumberList = res.data;
					} else {
						uni.$u.toast(res.msg);
					}
				});
			},
			//层级信息
			radioNumberClick(obj) {
				this.form.chamber = obj.name.toString();
				this.layernumberList.forEach((item, index) => {
					this.$set(item, 'checked', item.name === obj.name);
				});
				this.$refs.form.validate();
			},
			//上传图片
			uploadFilePromise(file) {
				return new Promise((resolve, reject) => {
					let a = uni.uploadFile({
						url: config.baseUrl + '/upload', // 仅为示例，非真实的接口地址
						filePath: file.url,
						name: 'file',
						formData: {
							user: 'test'
						},
						success: (res) => {
							setTimeout(() => {
								resolve(res)
							}, 1000)
						}
					});
				})
			},
			//上新增图片
			async afterRead(event) {
				let lists = [].concat(event.file);
				let fileListLen = this[`fileList${event.name}`].length;
				lists.map((item) => {
					this[`fileList${event.name}`].push({
						...item,
						status: "uploading",
						message: "上传中",
					});
				});
				for (let i = 0; i < lists.length; i++) {
					try {
						const result = await this.uploadFilePromise(lists[i]);
						if (result) {
							let item = this[`fileList${event.name}`][fileListLen];
							if (result.statusCode != 200) {
								const res = JSON.parse(result.data);
								const msg = JSON.stringify(res.msg);
								uni.showToast({
									title: msg,
									icon: 'none'
								})
								this[`fileList${event.name}`].splice(
									fileListLen,
									1
								);
							} else {
								//const res = JSON.parse(result.data);
								const res = JSON.parse(result.data);
								this[`fileList${event.name}`].splice(
									fileListLen,
									1,
									Object.assign(item, {
										status: "success",
										message: "",
										//url: result,
									})
								);
								this.form.fileid = res.fileid
								this.fileList3 = [{
									url: config.baseUrl + '/api/file-stream?id=' + res.fileid
								}]
								this.$refs.form.validate();
								fileListLen++;
							}
						}
					} catch (globalErr) {
						console.log('文件上传整体流程出错：', globalErr);
					}
				}
			},
			//删除图片操作
			deletePic() {
				this.fileList3 = []
			},
			// 入库操作（带表单验证）
			handleInbound() {
				var that = this;
				this.$refs.form.validate().then(valid => {
					if (valid) {
						//设置冰箱id
						that.form.fridgeid = that.fridgeid;
						addfood(that.form).then(res => {
							if (res.status == 200) {
								uni.$u.toast(res.msg);
								//重置表单
								that.form = that.resetform;
								that.fileList3 = [];
							} else {
								uni.$u.toast(res.msg);
							}
						})
						//console.log('入库数据：', this.form); // 实际项目可对接接口
					} else {
						uni.showToast({
							title: '表单验证失败',
							icon: 'none'
						});
					}
				});
			},
			// 取消操作
			handleCancel() {
				this.categoryList.forEach((item, index) => {
					this.$set(item, 'checked', false);
				});
				this.layernumberList.forEach((item, index) => {
					this.$set(item, 'checked', false);
				});
				//this.form = this.resetform;
				this.form = JSON.parse(JSON.stringify(this.resetform));
				// uni.showToast({
				// 	title: '取消操作',
				// 	icon: 'none'
				// });
			}
		},
		mounted() {
			this.listFridge(); //冰箱列表
			this.getListCategory(); //分类列表
		}
	};
</script>

<style scoped>
	.fridge-form-page {
		padding: 20rpx;
		/* background-color: #f9fafc; */
	}

	.page-title {
		text-align: center;
		font-size: 32rpx;
		font-weight: bold;
		margin-bottom: 30rpx;
		color: #333;
	}

	/* 表单项间距 */
	.form-item {
		/* margin-bottom: 10rpx; */
	}

	/* 输入框与图标对齐 */
	.input-with-suffix {
		margin-top: 10rpx;
	}

	.camera-icon {
		position: absolute;
		right: 20rpx;
		top: 50%;
		transform: translateY(-50%);
	}

	/* 标签组换行与间距 */
	.u-tag-group {
		flex-wrap: wrap;
	}

	.u-tag {
		margin-right: 15rpx;
		margin-bottom: 15rpx;
	}

	/* 底部按钮布局 */
	.btn-group {
		display: flex;
		justify-content: space-between;
		margin-top: 40rpx;
	}

	.btn-group .u-button {
		width: 45%;
		border-radius: 8rpx;
	}

	.category-tabs {
		display: flex;
		overflow-x: auto;
		white-space: nowrap;
		margin-bottom: 20rpx;
	}

	.category-tabs .u-tag {
		margin-right: 15rpx;
	}
</style>