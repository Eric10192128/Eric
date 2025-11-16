<template>
	<view>
		<view class="tag-with-badge" v-for="(item, index) in radios">
			<!-- 基础u-tag组件 -->
			<u-tag :text="item.name" :type="type" :value="item.value || item.name" :size=" size" :plain="!item.checked"
				:round="round" :disabled="disabled" :custom-style="customStyle" @click="radioClick(item)"
				class="base-tag">
			</u-tag>
			<!-- 数字标记 -->
			<view v-if="item.count > 0" class="badge" :style="badgeStyle">
				<text class="badge-text">{{ item.count }}</text>
			</view>
		</view>
	</view>
</template>

<script>
	import {
		props
	} from '../uni_modules/uview-ui/libs/mixin/mixin';

	export default {
		// name: 'TagWithBadge',
		props: {
			radios: {
				type: Array,
				default: () => [] // 默认为空数组
			},
			// 标签文本
			text: {
				type: String,
				default: ''
			},
			value: {
				type: String,
				default: ''
			},
			// 标签对应的数量
			count: {
				type: Number,
				default: 0
			},
			// 标签类型，同u-tag
			type: {
				type: String,
				default: 'primary'
			},
			// 标签大小，同u-tag
			size: {
				type: String,
				default: 'medium'
			},
			// 是否为圆角，同u-tag
			round: {
				type: Boolean,
				default: false
			},
			// 是否禁用，同u-tag
			disabled: {
				type: Boolean,
				default: false
			},
			// 自定义样式，同u-tag
			customStyle: {
				type: Object,
				default: () => ({})
			},
			// 徽章背景色
			badgeColor: {
				type: String,
				default: '#56A5FF'
			},
			// 徽章文字颜色
			badgeTextColor: {
				type: String,
				default: '#ffffff'
			},
			// 徽章大小
			badgeSize: {
				type: String,
				default: '16px'
			}
		},
		data() {
			return {
				index: 0,
				lists: []
			}
		},
		computed: {
			// 徽章样式
			badgeStyle() {
				return {
					backgroundColor: this.badgeColor,
					color: this.badgeTextColor,
					width: this.badgeSize,
					height: this.badgeSize,
					lineHeight: this.badgeSize
				}
			}
		},
		methods: {
			radioClick(obj) {
				this.$emit('radioClick', obj);
			}
		}
	}
</script>

<style scoped>
	.tag-with-badge {
		margin-top: 10px;
		position: relative;
		display: inline-block;
	}

	/* 徽章样式 */
	.badge {
		position: absolute;
		top: 1px;
		right: 12px;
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