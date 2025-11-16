<template>
	<view class="alert-items-wrapper">
		<!-- 标题 -->
		<view class="section-title">Alert Items</view>
		<!-- 单元格组（承载所有条目） -->
		<view class="alert-items-content">
			<u-cell-group :border="false">
				<!-- 取消默认边框，改用卡片样式 -->
				<u-cell v-for="(item, index) in alertList" :key="index" :border="false" class="alert-cell">
					<!-- 左侧：预警图标 + 食物图片 -->
					<template #icon>
						<view class="left-icons">
							<u-icon name="bell" :color="item.expiredays>=0?'#FFB30E':'#CD1333'" size="28" />
							<image :src="`${imgbaseUrl}/api/file-stream?id=${item.file_id}`" mode="aspectFit"
								class="food-img" />
						</view>
					</template>

					<!-- 中间：标题 + 描述 -->
					<template #title>
						<text :class="item.expiredays>=0?'item-title':'item-title-out'">
							{{ item.name }} ({{item.fridgename}}-{{item.layer}})</text>
					</template>
					<template #label>
						<text v-if="item.expiredays>=0" class="item-desc">{{ item.expiredays }}days left</text>
						<text v-else class="item-desc-out">{{0- item.expiredays }}days overdue</text>
					</template>

					<!-- 右侧：OUTBOUND 按钮 -->
					<template #right-icon>
						<u-button size="mini" type="primary" class="outbound-btn" @click="handleFoodOutbound(item)">
							OUTBOUND
						</u-button>
					</template>
				</u-cell>
			</u-cell-group>
		</view>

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
		<fridge-tab-bar :currentTab="currentTab" @tab-change="handleTabSwitch"></fridge-tab-bar>
	</view>
</template>
<script>
	import config from '@/common/config'
	import {
		listexpired,
		fooddelete
	} from '../../common/api.js'
	// 引入封装的底部导航组件
	import FridgeTabBar from '../../components/FridgeTabBar.vue'
	export default {
		components: {
			FridgeTabBar
		},
		data() {
			return {
				imgbaseUrl: config.baseUrl,
				currentTab: "alert",
				alertList: [],
				showFoodDialog: false,
				outitem: {}
			};
		},
		methods: {
			listExpired() {
				var that = this;
				listexpired({
					warningdays: 20
				}).then(res => {
					if (res.status == 200) {
						that.alertList = res.data;
					}
				});
			},
			closeFoodDialog() {
				this.showFoodDialog = false;
			},
			handleFoodOutbound(item) {
				this.showFoodDialog = true;
				this.outitem = item;
			},
			handleOutbound(item) {
				var that = this;
				// 这里编写“出库”的业务逻辑（如接口请求、状态变更等）
				fooddelete({
					foodidlist: [that.outitem.id]
				}).then(res => {
					if (res.status == 200) {
						uni.$u.toast(res.msg);
						that.listExpired();
						this.showFoodDialog = false;
					}
				})
			}
		},
		mounted() {
			this.listExpired(); //预警列表
		}
	};
</script>
<style scoped>
	.alert-items-wrapper {
		padding: 20rpx;
		/* background-color: #f7f9fc; */
		/* 页面背景，可选 */
	}

	.alert-items-content {
		/* height: 80%;
		overflow-y: auto; */
	}

	.section-title {
		font-size: 34rpx;
		font-weight: 600;
		color: #333;
		margin-bottom: 20rpx;
	}

	/* 单个条目的“卡片样式” */
	.alert-cell {
		border-radius: 12rpx;
		background-color: #fff;
		margin-bottom: 15rpx;
		box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.05);
		padding: 15rpx 20rpx;
		border: 1px solid #E4DFDFFF;
	}

	/* 左侧“预警图标 + 食物图”的容器 */
	.left-icons {
		display: flex;
		align-items: center;
	}

	/* 食物图片样式 */
	.food-img {
		width: 58rpx;
		height: 56rpx;
		margin-left: 10rpx;
	}

	/* 标题文字 */
	.item-title {
		font-size: 28rpx;
		color: #333;
	}

	.item-title-out {
		font-size: 28rpx;
		color: #CD1333;
	}

	/* 描述文字（剩余天数） */
	.item-desc {
		font-size: 24rpx;
		color: #666;
	}

	/* 描述文字（剩余天数） */
	.item-desc-out {
		font-size: 24rpx;
		color: #CD1333;
	}

	/* 右侧按钮样式 */
	.outbound-btn {
		border-radius: 8rpx;
		padding: 8rpx 20rpx;
		font-size: 24rpx;
	}

	.editfridge-content {
		padding: 80rpx 20rpx 40rpx;
	}
</style>