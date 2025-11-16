<template>
	<view>
		<view class="u-page__tag-item" v-for="(item, index) in options" :key="item.id || index">
			<u-tag :text="text || `选项${index + 1}`" :plain="!item.checked" :type="type" :name="index"
				@click="handleClick" />
		</view>
	</view>
</template>

<script>
	export default {
		props: {
			options: {
				type: Array,
				required: true
			}, // 数据源
			text: String, // 自定义标签文字（可选）
			type: {
				type: String,
				default: 'warning'
			}, // 标签类型
		},
		methods: {
			handleClick(name) {
				this.$emit('onItemClick', name, this.$props.options);
				//this.onItemClick(name, this.options);
			}
		}
	};
</script>