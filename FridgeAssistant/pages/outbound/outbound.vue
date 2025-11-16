<template>
	<view class="fridge-outbound-page">
		<!-- 页面标题 -->
		<!-- <view class="page-title">Eric's Fridge</view> -->

		<!-- 表单容器：管理整体表单逻辑 -->
		<u-form :model="form" ref="form">
			<!-- 1. 选择冰箱（下拉选择器） -->
			<u-text text="1. Select fridge" style="padding-top: 20rpx;"></u-text>
			<u-form-item labelWidth="0" label="" prop="fridge" borderBottom @click="showFridge = true;" ref="item1">
				<u--input v-model="form.fridge" disabled disabledColor="#ffffff"
					placeholder="Please choose a refrigerator" border="none"></u--input>
				<u-icon slot="right" name="arrow-right"></u-icon>
			</u-form-item>
			<u-action-sheet :show="showFridge" :actions="fridgeList" title="Please choose a refrigerator" description=""
				@close="showFridge = false" @select="fridgeSelect">
			</u-action-sheet>

			<!-- 2. 输入物品名称（带语音图标） -->
			<u-text text="2. input name" style="padding-top: 20rpx;"></u-text>
			<u-form-item>
				<u-input v-model="form.name" style="80%" placeholder="Enter food name" />
				<u--image src="/static/images/search.png"
					style=" position: absolute;width: 48rpx; height: 48rx;right: 20px;" height="48rpx" width="48rpx"
					hape="circle" @click="query"></u--image>
			</u-form-item>

			<!-- 3. 选择出库项（带单选的列表） -->
			<!-- <u-form-item label="3. select Outbound Item" label-position="left"></u-form-item> -->
			<!--v-for="(item, index) in outboundList" :key="index"-->
			<view class="outbound-content">
				<view class="outbound-item" v-for="(item, index) in outboundList" :key="index">
					<!-- 按钮样式 -->
					<image v-if="item.check" src="/static/images/check-on.png" @click="checked(item)" mode="aspectFit"
						class="check-img">
					</image>
					<image v-else src="/static/images/check-off.png" mode="aspectFit" @click="checked(item)"
						class="check-img"></image>
					<!-- 物品图片 -->
					<image :src="`${imgbaseUrl}/api/file-stream?id=${item.file_id}`" mode="widthFix" class="food-img">
					</image>
					<!-- 物品描述文字 -->
					<text v-if="item.expiredays>=0" class="item-desc">
						{{ item.name }} {{item.weight}} grams 2nd Layer{{item.layer}} {{ item.expiredays }}days
						left</text>
					<text v-else class="item-desc">
						{{ item.name }} {{item.weight}} grams 2nd Layer{{item.layer}} {{ 0-item.expiredays }}days
						overdue</text>
				</view>
			</view>

			<!-- 底部操作按钮 -->
			<view class="btn-group">
				<u-button type="primary" size="large" @click="handleFoodOutbound">
					OUTBOUND
				</u-button>
				<u-button type="default" style="background-color: #f0f0f0;" size="large" @click="handleCancel">
					RESET
				</u-button>
			</view>
		</u-form>
		<!-- 出库食物确认弹窗 -->
		<u-popup :show="showFoodDialog" :closeable='true' mode="center" @close="closeFoodDialog">
			<view class="editfridge-content" style="width: 200px;">
				<view>
					<text style="font-size: 12px;">Confirm outbound?</text>
				</view>
				<view style="float: right;">
					<u-button type="primary" style="width: 80rpx;" size="mini" @click="handleOutbound">
						<text>YES</text>
					</u-button>
				</view>
			</view>
		</u-popup>

		<!-- 引入封装的底部导航栏 -->
		<fridge-tab-bar :currentTab="currentTab"></fridge-tab-bar>
	</view>
</template>

<script>
	import config from '@/common/config'

	// 引入封装的底部导航组件
	import FridgeTabBar from '../../components/FridgeTabBar.vue'
	import {
		listfridge,
		listexpiredbyfridgeid,
		fooddelete
	} from '../../common/api.js'
	export default {
		components: {
			FridgeTabBar
		},
		data() {
			return {
				imgbaseUrl: config.baseUrl,
				currentTab: "outbound",
				showFridge: false,
				// 表单数据（双向绑定）
				form: {
					fridgeid: '', //冰箱id
					fridge: '', // 默认选中冰箱
					name: '' // 默认物品名称
				},
				// 冰箱下拉选项
				fridgeList: [],
				// 出库项数据（图片、描述）
				outboundList: [],
				ckeckList: [],
				showFoodDialog: false
			};
		},
		methods: {
			//选择冰箱
			fridgeSelect(e) {
				this.form.fridge = e.name;
				this.form.fridgeid = e.id;
				//查询冰箱食物
				this.getlistexpiredbyfridgeid();
			},
			query() {
				this.getlistexpiredbyfridgeid(); //获取冰箱对应的食物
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
							that.form.fridgeid = res.data[res.data.length - 1].id;
							that.fridgeid = res.data[res.data.length - 1].id;
							that.getlistexpiredbyfridgeid(); //获取冰箱对应的食物
						}
					} else {
						uni.$u.toast(res.msg);
					}
				}).catch(err => {})
			},
			//获取食物
			getlistexpiredbyfridgeid() {
				var that = this;
				listexpiredbyfridgeid(this.form).then(res => {
					if (res.status == 200) {
						that.outboundList = res.data;
					}

				});
			},
			//选中信息
			checked(item) {
				//循环食物列表
				this.outboundList.forEach(obj => {
					if (obj.id === item.id) {
						// 用 this.$set 强制触发响应式更新（Vue 官方推荐）
						this.$set(obj, 'check', !obj.check);
					}
				});
				this.getCheckData();
			},
			//获取选中得数据
			getCheckData() {
				//先清空
				this.ckeckList = [];
				this.outboundList.forEach(obj => {
					if (obj.check) {
						this.ckeckList.push(obj.id);
					}
				});
			},
			closeFoodDialog() {
				this.showFoodDialog = false;
			},
			handleFoodOutbound() {
				if (this.ckeckList.length > 0) {
					this.showFoodDialog = true;
					//uni.$u.toast(res.msg);
					// 此处可添加“调用出库接口”等业务逻辑
				} else {
					uni.$u.toast('Please select the data for outbound shipment');
				}
			},
			// 出库操作（可结合表单验证）
			handleOutbound() {
				var that = this;
				fooddelete({
					foodidlist: this.ckeckList
				}).then(res => {
					if (res.status == 200) {
						uni.$u.toast(res.msg);
						that.getlistexpiredbyfridgeid();
						that.ckeckList = [];
						that.showFoodDialog = false;
					}
				})
			},
			// 取消操作
			handleCancel() {
				//先清空
				this.ckeckList = [];
				this.form.name = "";
				this.outboundList.forEach(obj => {
					// 用 this.$set 强制触发响应式更新（Vue 官方推荐）
					this.$set(obj, 'check', false);
				});
				this.getlistexpiredbyfridgeid();
				//
				// uni.showToast({
				// 	title: 'Canceled',
				// 	icon: 'none'
				// });
			}
		},
		mounted() {
			this.listFridge(); //冰箱列表			 
		}
	};
</script>

<style scoped>
	.fridge-outbound-page {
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

	/* 出库项容器样式 */
	.outbound-content {
		max-height: 800rpx;
		/* 可根据需求调整最大高度 */
		overflow-y: auto;
		/* 垂直方向溢出时显示滚动条 */
		padding: 10rpx;
		/* 可选：增加内边距美化 */
		background-color: #fff;
		/* 可选：背景色匹配界面 */
		border-radius: 8rpx;
		/* 可选：圆角美化 */
	}

	.outbound-item {
		display: flex;
		align-items: center;
		margin-bottom: 20rpx;
		padding: 20rpx;
		background-color: #fff;
		border-radius: 8rpx;

	}

	/* 出库项描述文字样式 */
	.item-desc {
		font-size: 28rpx;
		line-height: 1.5;
	}

	.check-img {
		width: 40rpx;
		height: 40rpx;
		margin-left: 10rpx;
	}

	/* 食物图片样式 */
	.food-img {
		width: 60rpx;
		height: auto;
		margin-left: 28rpx;
		margin-right: 20rpx;
	}

	/* 底部按钮组布局 */
	.btn-group {
		display: flex;
		justify-content: space-between;
		margin-top: 40rpx;
	}

	.btn-group .u-button {
		width: 45%;
		border-radius: 8rpx;
	}

	.editfridge-content {
		padding: 80rpx 20rpx 40rpx;
	}
</style>