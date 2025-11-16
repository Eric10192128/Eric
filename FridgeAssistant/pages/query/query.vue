<template>
	<view class="fridge-page">
		<!-- 顶部区域：标题 + 冰箱选择 + 关键词输入 -->
		<view class="top-section">
			<!-- <text class="page-title">Eric's Fridge</text> -->
			<!-- 注意，如果需要兼容微信小程序，最好通过setRules方法设置rules规则 -->
			<u--form labelPosition="left" :model="form" ref="uForm">
				<u-form-item labelWidth="100px" label="Regriglist:" borderBottom @click="showFridge = true;"
					ref="item1">
					<u--input v-model="form.fridge" disabled disabledColor="#ffffff" placeholder="Please choose a refrigerator"
						border="none"></u--input>
					<u-icon slot="right" name="arrow-right"></u-icon>
				</u-form-item>

				<u-action-sheet :show="showFridge" :actions="fridgeList" title="Please choose a refrigerator" description=""
					@close="showFridge = false" @select="fridgeSelect">
				</u-action-sheet>
				<u-form-item labelWidth="100px" label="keyword:" borderBottom ref="item1">
					<u--input v-model="form.name" placeholder="Enter food name" border="none"></u--input>
					<u--image src="/static/images/search.png"
						style=" position: absolute;width: 48rpx; height: 48rx;right: 20px;" height="48rpx" width="48rpx"
						hape="circle" @click="queryfood"></u--image>
				</u-form-item>
			</u--form>
		</view>

		<!-- 分类标签栏：vegetable/meat/egg等 -->
		<view class="category-tabs">
			<tag-with-badge :radios="categoryList" :type='primary' @radioClick="radioClick"></tag-with-badge>
		</view>
		<!-- 物品列表区域：按冷藏/冷冻分组展示 -->
		<view class="goods-list">
			<view class="goods-group"
				:style="{ backgroundColor: group.category === 'refrigerate' ? '#e6f7ff' : '#ccdbfa' }"
				v-for="(group, index) in goodsGroups" :key="index">
				<!-- 冷藏/冷冻图标 -->
				<image :src="`/static/images/${group.category}.png`"
					style="width: 58rpx; height: 58rpx; margin-right: 10rpx;" />
				<!--可以左右滑动-->
				<view class="image-scroll-container">
					<view class="image-list">
						<image v-for="(item, deilIndex) in group.foods" :key="deilIndex"
							:src="`${imgbaseUrl}/api/file-stream?id=${item.file_id}`" class="scroll-image" />
					</view>
				</view>
				<!-- 右侧层数数字标记 -->
				<view class="number_layers"><u-badge :value="group.layer"
						:bgColor="group.category === 'refrigerate' ? '#56A5FF' : '#3257DFFF'" /></view>
			</view>
		</view>
		<!-- 引入封装的底部导航栏 -->
		<fridge-tab-bar :currentTab="currentTab" @tab-change="handleTabSwitch"></fridge-tab-bar>
	</view>
</template>

<script>
	import config from '@/common/config'
	import {
		listfridge,
		listcategorybyid,
		listfood
	} from '../../common/api.js'
	// 引入封装的底部导航组件
	import FridgeTabBar from '../../components/FridgeTabBar.vue'
	import TagWithBadge from '../../components/TagWithBadge.vue'
	export default {
		components: {
			FridgeTabBar,
			TagWithBadge
		},
		props: {

		},
		computed: {},
		data() {
			return {
				imgbaseUrl: config.baseUrl,
				currentTab: "query",
				showFridge: false,
				primary: "primary",
				form: {
					name: '',
					fridge: '',
					fridgeid: '',
					category: ''
				},
				fridgeList: [],
				fridgeid: "",
				radio: '',
				switchVal: false,
				activeColor: "",
				selectedFridge: 'Fridge1',
				keyword: 'name,category',
				// 分类标签数据
				categoryList: [],
				// 物品组数据（图标、图片、右侧标记）
				goodsGroups: []
			}
		},
		methods: {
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
							that.getCatoyCount(); //获取冰箱对应的层级数量
							that.getlistfood();
						}
					} else {
						uni.$u.toast(res.msg);
					}
				}).catch(err => {})
			},
			//获取分类数量
			getCatoyCount() {
				var that = this
				listcategorybyid({
					fridgeid: that.fridgeid
				}).then(res => {
					if (res.status == 200) {
						that.categoryList = res.data;
					} else {
						uni.$u.toast(res.msg);
					}
				});
			},
			//选择冰箱
			fridgeSelect(e) {
				this.form.fridge = e.name
				this.form.fridgeid = e.id;
				this.fridgeid = e.id;
				this.getCatoyCount(); //获取冰箱对应的层级数量
				//先清空分类
				this.form.category = "";
				this.getlistfood();
			},
			// 选项分类
			radioClick(obj) {
				this.form.category = obj.name;
				this.categoryList.forEach((item, index) => {
					this.$set(item, 'checked', item.name === obj.name);
				});
				// 查询食物
				this.getlistfood();
			},
			// 获取食物
			getlistfood() {
				var that = this;
				listfood(this.form).then(res => {
					if (res.status == 200) {
						that.goodsGroups = res.data;
					}
				});
			},
			// 获取食物信息
			queryfood() {
				this.getlistfood();
			},
			handleChange(index, value) {
				console.log('change index:', index, 'value:', value);
			},
			handleTabSwitch(tabName) {
				// 处理导航切换逻辑（如路由跳转）
				console.log('切换到导航：', tabName)
				// 示例：uni.navigateTo({ url: `/pages/${tabName}/${tabName}` })
			}
		},
		onReady() {
			//如果需要兼容微信小程序，并且校验规则中含有方法等，只能通过setRules方法设置规则。
			//this.$refs.uForm.setRules(this.rules)
		},
		mounted() {
			this.listFridge(); //冰箱列表
			//this.getListCategory(); //分类列表
		}
	}
</script>

<style scoped lang="scss">
	.fridge-page {
		padding: 20rpx;
	}

	// .top-section {
	// 	margin-bottom: 30rpx;
	// }

	.page-title {
		font-size: 36rpx;
		font-weight: bold;
		display: block;
		margin-bottom: 20rpx;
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

	.goods-list {
		margin-bottom: 20rpx;
	}

	.goods-group {
		display: flex;
		align-items: center;
		margin-bottom: 15rpx;
		padding: 15rpx;
		border-radius: 10rpx;
	}

	/* 徽章样式 */
	.badge {
		position: absolute;
		top: -8px;
		right: -8px;
		border-radius: 50%;
		display: flex;
		align-items: center;
		justify-content: center;
		font-size: 12px;
		transform: translate(50%, -50%);
		z-index: 10;
		padding: 0;
		min-width: 16px;
	}

	.badge-text {
		font-size: 10px;
		line-height: 1;
	}

	/* 调整标签样式以容纳徽章 */
	.base-tag {
		position: relative;
		padding-right: 8px;
	}

	.image-scroll-container {
		display: flex;
		width: 100%;
		padding: 16rpx;
		box-sizing: border-box;
		overflow-x: auto;
		/* 水平滚动 */
		scrollbar-width: none;
		-ms-overflow-style: none;
	}

	.image-scroll-container::-webkit-scrollbar {
		display: none;
	}

	.image-list {
		display: flex;
		gap: 15rpx;
		/* 图片间距 */
	}

	.scroll-image {
		width: 58rpx;
		/* 固定图片宽度 */
		height: 56rpx;
		border-radius: 8rpx;
	}

	.number_layers {
		margin-left: auto;
		/* 自动推到容器右侧 */
	}
</style>