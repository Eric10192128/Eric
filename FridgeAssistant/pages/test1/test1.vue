<template>
	<view class="outbound-select">
		<!-- 标题 -->
		<view class="section-title">3. select Outbound Item</view>
		<!-- 单选组：绑定选中项的索引 -->
		<u-radio-group v-model="selectedItemIndex" placement="column">
			<!-- 循环渲染出库项 -->
			<u-radio v-for="(item, index) in outboundItems" :key="index" :name="index" shape="circle">
				<!-- 单个选项的内容容器：图片 + 文字 -->
				<view class="radio-item">
					<image :src="item.img" class="item-img" />
					<text class="item-desc">{{ item.desc }}</text>
				</view>
			</u-radio>
		</u-radio-group>
	</view>
</template>
<script>
	export default {
		data() {
			return {
				selectedItemIndex: 0, // 默认选中第一个选项
				outboundItems: [{
						img: 'http://127.0.0.1:5000/api/file-stream?id=a8c995c5-e3b4-4a0a-91d7-476356ac8154', // 替换为实际图片路径
						desc: 'Beef 500 grams 2nd Layer5 days left'
					},
					{
						img: 'http://127.0.0.1:5000/api/file-stream?id=a8c995c5-e3b4-4a0a-91d7-476356ac8154',
						desc: 'Beef 500 grams 2nd Layer5 days left'
					},
					{
						img: 'http://127.0.0.1:5000/api/file-stream?id=a8c995c5-e3b4-4a0a-91d7-476356ac8154',
						desc: 'Beef 500 grams 2nd Layer5 days left'
					},
					{
						img: 'http://127.0.0.1:5000/api/file-stream?id=a8c995c5-e3b4-4a0a-91d7-476356ac8154',
						desc: 'Beef 500 grams 2nd Layer5 days left'
					}
				]
			};
		}
	};
</script>
<style scoped>
	.outbound-select {
		padding: 20rpx;
	}

	.section-title {
		font-size: 28rpx;
		color: #666;
		margin-bottom: 20rpx;
	}

	/* 单个单选项的卡片样式 */
	.radio-item {
		display: flex;
		align-items: center;
		width: 100%;
		padding: 20rpx;
		background-color: #fff;
		border-radius: 8rpx;
		margin-bottom: 15rpx;
		box-shadow: 0 2rpx 6rpx rgba(0, 0, 0, 0.05);
	}

	/* 图片样式 */
	.item-img {
		width: 60rpx;
		height: 60rpx;
		margin-right: 15rpx;
	}

	/* 文字描述样式 */
	.item-desc {
		font-size: 26rpx;
		line-height: 1.5;
	}

	/* 调整单选按钮与内容的对齐方式 */
	.u-radio {
		align-items: center;
	}
</style>