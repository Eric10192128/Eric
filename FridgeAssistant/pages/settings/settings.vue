<template>
	<view class="fridge-page">
		<!-- 标题 -->
		<!-- <view class="page-title">Eric's Fridge</view> -->
		<!-- 用户名 -->
		<u-text type="info" style="padding-bottom: 20rpx;" text="User Name"></u-text>
		<u-input :disabled="disabled" v-model="username" />

		<!-- 操作栏（冰箱list、add） -->
		<view class="u-demo-block__content">
			<u-text type="info" text="Regriglist" style="padding-top: 20rpx;"></u-text>
			<u-row customStyle="margin-bottom: 10px">
				<u-col span="8">
					<u--form>
						<u-form-item labelWidth="" label="" prop="userInfo.fridge" borderBottom
							@click="showFridge = true;" ref="item1">
							<u--input v-model="userInfo.fridge" disabled disabledColor="#ffffff" placeholder="Please choose a refrigerator"
								border="none"></u--input>
							<u-icon slot="right" name="arrow-right"></u-icon>
						</u-form-item>
					</u--form>
					<u-action-sheet :show="showFridge" :actions="actions" title="Please choose a refrigerator" description=""
						@close="showFridge = false" @select="fridgeSelect">
					</u-action-sheet>
				</u-col>
				<u-col span="2">
					<view class="action-item" @click="handleAdd">
						<u-icon name="plus" color="#3B82F6" size="18" />
						<text>add</text>
					</view>
				</u-col>
				<u-col span="2">
					<view class="action-item" @click="handleDelete">
						<u-icon name="minus" color="#f60b56" size="18" />
						<text>delete</text>
					</view>
				</u-col>
			</u-row>
		</view>

		<!-- 层级列表（Layer No + 温度图标 + 删除图标） -->
		<view class="layer-list">
			<!-- 冷藏层（浅蓝色背景） -->
			<view class="u-demo-block__content">
				<u-row customStyle="margin-bottom: 10px">
					<u-col span="4">
						<view>Layer No</view>
					</u-col>
					<u-col span="4" style="text-align: center;">
						<view>Temperat</view>
					</u-col>
					<u-col span="4" style="text-align: right;">
						<view>Operate</view>
					</u-col>
				</u-row>
			</view>
			<!-- 冷冻、冷冻层 -->
			<view v-for="(item, index) in coolLayers" :key="index" :class="`layer-row ${item.leibie}`">
				<view class=" layer-number">{{ item.no }}</view>
				<image :src="`/static/images/${item.leibie}.png`" style="width: 58rpx; height: 58rpx;
					margin-right: 10rpx;" />
				<u-icon name="trash" color="#EF4444" size="24" @click="deleteLayer(item.id)" />
			</view>
		</view>

		<!-- 添加层级按钮 -->
		<view class="add-layer" @click="addLayer">
			<u-icon name="plus" color="#6B7280" size="18" />
			<text> add Layer</text>
		</view>
		<!-- 删除冰箱确认弹窗 -->
		<u-popup :show="showFridgeDeleteDialog" :closeable='true' mode="center" @close="closeFridgeDeleteDialog">
			<view class="editfridge-content" style="width: 200px;">
				<view>
					<text style="font-size: 12px;">Confirm deletion?</text>
				</view>
				<view style="float: right;">
					<u-button type="primary" style="width: 80rpx;" size="mini" @click="handleFridgeDelete">
						<text>YES</text>
					</u-button>
				</view>
			</view>
		</u-popup>
		<!-- 冰箱弹框 -->
		<u-popup :show="fridgeshow" :round="10" :closeable='true' mode="center" @close="fridgeclose" @open="fridgeopen">
			<view class="editfridge-content">
				<!-- 冰箱表单 -->
				<u-form :model="fridgeForm" ref="fridgeForm" :rules="fridgeRules" class="form">
					<!-- 冰箱名称 -->
					<u-form-item label-width="0" prop="name">
						<u-input v-model="fridgeForm.name" placeholder="fridge name" type="text" />
					</u-form-item>
				</u-form>
				<!-- 保存按钮 -->
				<view class="save-btn">
					<u-button type="primary" @click="handlesaveFridge">
						<text>SAVE</text>
						<image src="/static/images/reggister.png" mode="widthFix" class="save-img" />
					</u-button>
				</view>
			</view>
		</u-popup>
		<!-- 冰箱层级弹框 -->
		<u-popup :show="fridgelayershow" :round="10" :closeable='true' mode="center" @close="fridgelayerclose"
			@open="fridgelayeropen">
			<view class="editfridge-content">
				<u-form :model="fridgelayerForm" ref="fridgelayerForm" :rules="fridgelayerRules" class="form">
					<!-- 冰箱层级 -->
					<u-form-item label="layer No" labelPosition="left" label-width="75" prop="layer" borderBottom>
						<u-input v-model="fridgelayerForm.layer" placeholder="fridge layer" type="number" />
					</u-form-item>
					<!-- 冰箱类型 -->
					<u-form-item labelWidth="75" label="category" labelPosition="left" prop="category" borderBottom
						@click="showlayerFridge = true;" ref="item1">
						<u--input v-model="fridgelayerForm.category" disabled disabledColor="#ffffff"
							placeholder="Please select a category" border="none"></u--input>
						<u-icon slot="right" name="arrow-right"></u-icon>
					</u-form-item>
					<u-action-sheet :show="showlayerFridge" :actions="layeractions" title="Please select a category"
						description="" @close="showlayerFridge = false" @select="fridgelayerSelect">
					</u-action-sheet>
				</u-form>
				<!-- 保存按钮 -->
				<view class="save-btn">
					<u-button type="primary" @click="handlesaveFridgelayer">
						<text>SAVE</text>
						<image src="/static/images/reggister.png" mode="widthFix" class="save-img" />
					</u-button>
				</view>
			</view>
		</u-popup>
		<!-- 删除层级确认弹窗 -->
		<u-popup :show="showDeleteDialog" :closeable='true' mode="center" @close="closeDeleteDialog">
			<view class="editfridge-content" style="width: 200px;">
				<view>
					<text style="font-size: 12px;">Confirm deletion?</text>
				</view>
				<view style="float: right;">
					<u-button type="primary" style="width: 80rpx;" size="mini" @click="handleLayerDelete">
						<text>YES</text>
					</u-button>
				</view>
			</view>
		</u-popup>
		<!-- <u-dialog v-model="showDeleteDialog" title="确认删除" content="确定要删除这条记录吗？删除后将无法恢复。" :show-cancel-button="true"
			cancel-color="#606266" confirm-color="#f56c6c" @confirm="handleDelete" @cancel="handleCancel"></u-dialog> -->

		<!-- 引入封装的底部导航栏 -->
		<fridge-tab-bar :currentTab="currentTab" @tab-change="handleTabSwitch"></fridge-tab-bar>
	</view>
</template>

<script>
	// 引入封装的底部导航组件
	import FridgeTabBar from '../../components/FridgeTabBar.vue'
	import {
		addfridge,
		listfridge,
		addfridgelayer,
		delfridgelayer,
		listfridgelayer,
		deletefridge
	} from '../../common/api.js'
	export default {
		components: {
			FridgeTabBar
		},
		data() {
			return {
				currentTab: "settings",
				disabled: true,
				showFridge: false,
				username: "",
				userInfo: {
					fridgeid: "",
					fridge: ""
				},
				actions: [],
				coolLayers: [],
				fridgeshow: false,
				fridgeRules: {
					name: [{
							required: true,
							message: 'Please fill in the name format',
							trigger: 'blur'
						},
						// 其他验证规则...
					]
				},
				fridgeForm: {
					name: ""
				},
				fridgelayershow: false,
				fridgelayerForm: {
					fridgeid: "",
					layer: "",
					category: ""
				},
				fridgelayerRules: {
					layer: [{
							required: true,
							message: 'Please fill in the layer',
							trigger: 'blur'
						},
						// 其他验证规则...
					],
					category: [{
							required: true,
							message: 'Please select a type',
							trigger: 'blur'
						}
						// 其他验证规则...
					]
				},
				showlayerFridge: false,
				layeractions: [{
						name: "refrigerate",
						value: "refrigerate"
					},
					{
						name: "freeze",
						value: "freeze"
					}
				],
				showFridgeDeleteDialog: false,
				showDeleteDialog: false,
				layerid: ""
			};
		},
		methods: {
			fridgeSelect(e) {
				this.userInfo.fridge = e.name;
				this.fridgeForm.fridgeid = e.id;
				this.listFridgeLayer();
			},
			handleAdd() {
				this.fridgeshow = true;
			},
			handleDelete() {
				this.showFridgeDeleteDialog = true;
			},
			//删除冰箱
			handleFridgeDelete() {
				var that = this;
				if (this.fridgeForm.fridgeid) {
					deletefridge({
						id: this.fridgeForm.fridgeid
					}).then(res => {
						if (res.status == 200) {
							uni.$u.toast(res.msg);
							that.showFridgeDeleteDialog = false;
							//再查询
							that.listFridge();
						} else {
							uni.$u.toast(res.msg);
						}
					});
				}
			},
			//关闭冰箱弹窗
			fridgeclose() {
				this.fridgeshow = false;
				this.fridgeForm.name = "";
			},
			//打开冰箱弹窗
			fridgeopen() {
				this.fridgeForm.name = "";
			},
			//添加冰箱
			handlesaveFridge() {
				var that = this;
				this.$refs.fridgeForm.validate().then(res => {
					addfridge(that.fridgeForm).then(
						res => {
							if (res.status == 200) {
								//添加成功
								that.fridgeclose();
								that.listFridge();
							} else {
								uni.$u.toast(res.msg);
							}
						}).catch(err => {})
				}).catch(errors => {
					//uni.$u.toast('校验失败')
				})
			},
			//冰箱列表
			listFridge() {
				var that = this;
				listfridge().then(res => {
					if (res.status == 200) {
						that.actions = res.data;
						//默认绑定最后一个
						if (res.data.length > 0) {
							that.userInfo.fridge = res.data[res.data.length - 1].name;
							that.fridgeForm.fridgeid = res.data[res.data.length - 1].id;
							that.listFridgeLayer();
						}
					} else {
						uni.$u.toast(res.msg);
					}
				}).catch(err => {})
			},
			//打开冰箱层级弹窗
			fridgelayeropen() {

			},
			//打开冰箱层级弹窗
			fridgelayerclose() {
				this.fridgelayershow = false;
			},
			//保存冰箱层级信息
			handlesaveFridgelayer() {
				var that = this;
				this.$refs.fridgelayerForm.validate().then(res => {
					//校验成功后
					debugger
					that.fridgelayerForm.fridgeid = that.fridgeForm.fridgeid;
					//添加冰箱层级
					addfridgelayer(that.fridgelayerForm).then(
						res => {
							if (res.status == 200) {
								//添加成功
								that.fridgelayerclose();
								that.listFridgeLayer();
							} else {
								uni.$u.toast(res.msg);
							}
						}).catch(err => {})
				}).catch(errors => {
					//uni.$u.toast('校验失败')
				})
			},
			//选择层级分类
			fridgelayerSelect(e) {
				this.fridgelayerForm.category = e.name
			},
			//根据冰箱id获取层级信息
			listFridgeLayer() {
				var that = this;
				listfridgelayer({
					fridgeid: this.fridgeForm.fridgeid
				}).then(
					res => {
						if (res.status == 200) {
							that.coolLayers = res.data
						} else {
							uni.$u.toast(res.msg);
						}
					}).catch(err => {})
			},
			deleteLayer(id) {
				this.layerid = id;
				this.showDeleteDialog = true;
			},
			//删除操作
			handleLayerDelete() {
				var that = this;
				delfridgelayer({
					id: this.layerid
				}).then(res => {
					if (res.status == 200) {
						that.showDeleteDialog = false;
						uni.$u.toast(res.msg);
						that.listFridgeLayer()
					} else {
						uni.$u.toast(res.msg);
					}
				});
				// 实际项目中可在此编写删除逻辑 delfridgelayer
			},
			addLayer() {
				this.fridgelayerForm.layer = "";
				this.fridgelayerForm.category = "";
				this.fridgelayershow = true;
				// 实际项目中可在此编写添加逻辑
			},
			closeFridgeDeleteDialog() {
				this.showFridgeDeleteDialog = false;
			},
			closeDeleteDialog() {
				this.showDeleteDialog = false;
			},
			handleSave() {
				uni.showToast({
					title: "保存",
					icon: "none"
				});
			},
			handleCancel() {
				uni.showToast({
					title: "取消",
					icon: "none"
				});
			},
		},
		mounted() {
			// 初始化获取列表信息
			debugger
			this.username = uni.getStorageSync("userName")
			this.listFridge();
		}
	};
</script>

<style scoped>
	.fridge-page {
		padding: 20rpx;
		/* background: conic-gradient( from 134.99999999999994deg at 78.58985066413884% 49.99999850988388%, #B9DAFB 0%, #9895EE 79%, #ECACAD 100%, #C55492 100%);
		 */
		border-radius: 0px 0px 0px 0px;
		/* opacity: 0.5; */
		/* filter: blur(100px); */
	}

	.page-title {
		text-align: center;
		font-size: 32rpx;
		font-weight: 600;
		margin: 30rpx 0;
		color: #1F2937;
	}

	.action-bar {
		display: flex;
		/* justify-content: space-around; */
		margin: 20rpx 0;
	}

	.action-item {
		display: flex;
		flex-direction: column;
		align-items: center;
	}

	.action-item text {
		font-size: 24rpx;
		color: #4B5563;
		margin-top: 10rpx;
	}

	.layer-list {
		margin: 20rpx 0;
	}

	.layer-row {
		display: flex;
		justify-content: space-between;
		align-items: center;
		padding: 20rpx;
		border-radius: 12rpx;
		margin-bottom: 15rpx;
		box-shadow: 0 2rpx 8rpx rgba(0, 0, 0, 0.05);
	}

	.layer-row.refrigerate {
		background-color: #E0F2FE;
	}

	.layer-row.freeze {
		background-color: #E0E7FF;
	}

	.layer-number {
		width: 56rpx;
		height: 56rpx;
		border-radius: 50%;
		background-color: #56A5FF;
		color: #fff;
		display: flex;
		align-items: center;
		justify-content: center;
		font-weight: bold;
	}

	.add-layer {
		display: flex;
		align-items: center;
		justify-content: center;
		padding: 20rpx;
		background-color: #F3F4F6;
		border-radius: 12rpx;
		margin: 20rpx 0;
		color: #6B7280;
	}

	.btn-group {
		display: flex;
		justify-content: space-between;
	}

	.btn-group .u-button {
		width: 45%;
		border-radius: 30rpx;
	}

	.editfridge-content {
		padding: 80rpx 20rpx 40rpx;
	}

	/* 保存冰箱按钮 */
	.save-btn {
		display: flex;
		width: 80%;
		margin: 30rpx auto;
	}

	.save-img {
		display: flex;
		width: 40rpx;
		margin-left: 40rpx;
	}
</style>