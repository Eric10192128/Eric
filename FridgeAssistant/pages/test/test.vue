<template>
	<view class="alert-items-wrapper">
		<!-- 标题 -->
		<view class="section-title">Alert Items</view>
		<!-- 单元格组（承载所有条目） -->
		<u-cell-group>
			<!-- 取消默认边框，改用卡片样式 -->
			<u-cell v-for="(item, index) in alertList" :key="index" :border="false" class="alert-cell">
				<!-- 左侧：预警图标 + 食物图片 -->
				<template #icon>
					<view class="left-icons">
						<u-icon :name="item.warnIcon" :color="item.warnColor" size="28" />
						<image :src="item.foodImg" mode="aspectFit" class="food-img" />
					</view>
				</template>

				<!-- 中间：标题 + 描述 -->
				<template #title>
					<text class="item-title">{{ item.title }}</text>
				</template>
				<template #label>
					<text class="item-desc">{{ item.daysLeft }}</text>
				</template>

				<!-- 右侧：OUTBOUND 按钮 -->
				<template #right-icon>
					<u-button size="mini" type="primary" class="outbound-btn" @click="handleOutbound(item)">
						OUTBOUND
					</u-button>
				</template>
			</u-cell>
		</u-cell-group>
	</view>
</template>
<script>
	export default {
		data() {
			return {
				alertList: [{
						warnIcon: 'bell', // uView内置图标（也可自定义图片路径）
						warnColor: '#ff0000', // 预警图标颜色（红色虚线款）
						foodImg: 'http://127.0.0.1:5000/api/file-stream?id=a8c995c5-e3b4-4a0a-91d7-476356ac8154', // 食物图片路径
						title: 'Beef',
						daysLeft: '1 days left'
					},
					{
						warnIcon: 'bell',
						warnColor: '#ff0000', // 红色实线款
						foodImg: 'http://127.0.0.1:5000/api/file-stream?id=a8c995c5-e3b4-4a0a-91d7-476356ac8154',
						title: 'Beef',
						daysLeft: '1 days left'
					},
					{
						warnIcon: 'bell',
						warnColor: '#ff0000',
						foodImg: 'http://127.0.0.1:5000/api/file-stream?id=a8c995c5-e3b4-4a0a-91d7-476356ac8154',
						title: 'Beef',
						daysLeft: '1 days left'
					},
					{
						warnIcon: 'bell',
						warnColor: '#ffff00', // 黄色虚线款
						foodImg: 'http://127.0.0.1:5000/api/file-stream?id=a8c995c5-e3b4-4a0a-91d7-476356ac8154',
						title: 'Beef',
						daysLeft: '1 days left'
					},
					{
						warnIcon: 'bell',
						warnColor: '#ffaa00', // 橙色实线款
						foodImg: '/static/beef.png',
						title: 'Beef',
						daysLeft: '1 days left'
					}
				]
			};
		},
		methods: {
			handleOutbound(item) {
				console.log('点击“OUTBOUND”，对应条目：', item);
				// 这里编写“出库”的业务逻辑（如接口请求、状态变更等）
			}
		}
	};
</script>
<style scoped>
	.alert-items-wrapper {
		padding: 20rpx;
		background-color: #f7f9fc;
		/* 页面背景，可选 */
	}

	.section-title {
		font-size: 32rpx;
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
	}

	/* 左侧“预警图标 + 食物图”的容器 */
	.left-icons {
		display: flex;
		align-items: center;
	}

	/* 食物图片样式 */
	.food-img {
		width: 40rpx;
		height: 40rpx;
		margin-left: 10rpx;
	}

	/* 标题文字 */
	.item-title {
		font-size: 28rpx;
		color: #333;
	}

	/* 描述文字（剩余天数） */
	.item-desc {
		font-size: 24rpx;
		color: #666;
	}

	/* 右侧按钮样式 */
	.outbound-btn {
		border-radius: 8rpx;
		padding: 8rpx 20rpx;
		font-size: 24rpx;
	}
</style>