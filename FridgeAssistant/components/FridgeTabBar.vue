<template>
	<!-- u-tabbar 实现底部导航，v-model绑定当前选中项 -->
	<u-tabbar v-model="currentTab" @change="onTabChange">
		<u-tabbar-item name="Inbound" icon="plus-circle" text="Inbound"></u-tabbar-item>
		<u-tabbar-item name="outbound" icon="minus-circle" text="Outbound"></u-tabbar-item>
		<u-tabbar-item name="query" icon="search" text="Query"></u-tabbar-item>
		<u-tabbar-item name="alert" icon="bell" text="Alert"></u-tabbar-item>
		<u-tabbar-item name="settings" icon="setting" text="Settings"></u-tabbar-item>
	</u-tabbar>
</template>

<script>
	export default {
		props: {
			currentTab: String
		},
		data() {
			return {
				//currentTab: '', // 默认选中“Query”
				routeList: [{
						"name": "Inbound",
						"path": "/pages/inbound/inbound"
					},
					{
						"name": "outbound",
						"path": "/pages/outbound/outbound"
					},
					{
						"name": "query",
						"path": "/pages/query/query"
					},
					{
						"name": "alert",
						"path": "/pages/alert/alert"
					},
					{
						"name": "settings",
						"path": "/pages/settings/settings"
					}
				]
			}
		},
		methods: {
			onTabChange(tabName) {
				// 从 routeList 中查找 name 与 tabName 匹配的路由项
				const matchedRoute = this.routeList.find(item => item.name === tabName);
				//this.currentTab = tabName;
				if (matchedRoute && matchedRoute.path) {
					// 找到有效路由且 path 不为空 → 执行跳转
					uni.navigateTo({
						url: matchedRoute.path
					});
				} else {
					// 未找到匹配项，或 path 为空 → 异常处理（如打印提示）
					console.log(`未找到 ${tabName} 对应的有效路由`);
					// 可选：默认跳转或其他逻辑
				}
			}
		}
	}
</script>

<style scoped>
	/* 可选：自定义导航栏样式 */
</style>