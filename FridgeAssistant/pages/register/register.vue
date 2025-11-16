<template>
	<view class="sign-up-container">
		<!-- 注册标题 -->
		<view class="title">Sign up</view>

		<!-- 表单容器 -->
		<u-form :model="form" ref="formRef" :rules="rules">
			<!-- 用户名输入 -->
			<u-form-item label="" labelWidth="0rpx" prop="userName" border-bottom>
				<u-input v-model="form.userName" placeholder="user name" prefix-icon="account" />
			</u-form-item>

			<!-- 邮箱输入（带验证对勾） -->
			<u-form-item label="" labelWidth="0rpx" prop="mailAddress" border-bottom>
				<u-input v-model="form.mailAddress" placeholder="mail address" prefix-icon="email" />
				<!-- 绿色验证对勾（邮箱含@时显示） -->
				<u-icon name="checkmark-circle-fill" color="#07C160" size="24" v-if="isMailValid" />
			</u-form-item>

			<!-- 密码输入（带显示/隐藏） -->
			<u-form-item label="" labelWidth="0rpx" prop="password" border-bottom>
				<u--input v-model="form.password" :type="pwdType1" placeholder="password" prefix-icon="lock" />
				<u--image :src="pwdType1 === 'password' 
				    ? '/static/images/pwd_hidden.png'
				    : '/static/images/pwd_show.png'" style=" position: absolute;width: 48rpx; height: 48rx;right: 20px;"
					height="48rpx" width="48rpx" hape="circle" @click="togglePwd(1)"></u--image>
			</u-form-item>

			<!-- 再次输入密码（带显示/隐藏） -->
			<u-form-item label="" labelWidth="0rpx" prop="passwordAgain" border-bottom>
				<u-input v-model="form.passwordAgain" :type="pwdType2" placeholder="input password again"
					prefix-icon="lock" />
				<u--image :src="pwdType2 === 'password'
					    ? '/static/images/pwd_hidden.png'
					    : '/static/images/pwd_show.png'" style=" position: absolute;width: 48rpx; height: 48rx;right: 20px;"
					height="48rpx" width="48rpx" hape="circle" @click="togglePwd(2)"></u--image>
			</u-form-item>
		</u-form>
		<!-- 注册按钮 -->
		<view class="register-btn">
			<u-button type="primary" @click="handleRegister">
				<text>REGISTER</text>
				<!-- <u-icon name="arrow-right" size="20" /> -->
				<image src="/static/images/reggister.png" mode="widthFix" class="register-img" />
			</u-button>
		</view>
	</view>
</template>

<script>
	import {
		register
	} from '../../common/api.js'

	export default {
		data() {
			return {
				form: {
					userName: '', // 用户名
					mailAddress: '', // 邮箱
					password: '', // 密码
					passwordAgain: '' // 再次输入密码
				},
				// 验证规则
				rules: {
					userName: [{
						required: true,
						message: '请输入用户名',
						trigger: 'blur'
					}],
					mailAddress: [{
							required: true,
							message: '请输入邮箱',
							trigger: 'blur'
						},
						{
							type: 'email',
							message: '请输入正确的邮箱格式',
							trigger: ['blur', 'change']
						}
					],
					password: [{
							required: true,
							message: '请输入密码',
							trigger: 'blur'
						},
						{
							min: 6,
							max: 20,
							message: '密码长度需在 6-20 个字符之间',
							trigger: 'blur'
						}
					],
					passwordAgain: [{
							required: true,
							message: '请再次输入密码',
							trigger: 'blur'
						},
						{
							// 自定义验证：两次密码是否一致
							validator: (rule, value, callback) => {
								if (value !== this.form.password) {
									callback(new Error('两次输入的密码不一致'));
								} else {
									callback();
								}
							},
							trigger: 'blur'
						}
					]
				},
				isMailValid: false, // 邮箱是否验证通过（控制对勾显示）
				pwdType1: 'password', // 第一个密码框的类型（password：隐藏；text：显示）
				pwdType2: 'password' // 第二个密码框的类型
			}
		},
		methods: {
			// 1. 单独定义密码一致性验证函数（避免匿名函数可能的问题）
			validatePassword(rule, value, callback) {
				if (value !== this.form.password) {
					callback(new Error('两次输入的密码不一致'));
				} else {
					callback();
				}
			},
			// 切换密码显示/隐藏
			togglePwd(type) {
				if (type === 1) {
					this.pwdType1 = this.pwdType1 === 'password' ? 'text' : 'password';
				} else {
					this.pwdType2 = this.pwdType2 === 'password' ? 'text' : 'password';
				}
			},
			// 注册按钮：触发表单验证
			handleRegister() {
				var that = this;
				this.$refs.formRef.validate().then(res => {
					debugger
					register(that.form).then(
						res => {
							debugger
							if (res.status == 200) {
								uni.navigateTo({
									url: '/pages/login/login'
								});
							} else {
								uni.$u.toast(res.msg);
							}
						}).catch(err => {})
				}).catch(errors => {
					//uni.$u.toast('校验失败')
				})
			}
		},
		watch: {
			// 监听邮箱输入，简单模拟“含@则验证通过”（实际需更严谨的正则验证）
			// 'form.mailAddress'(val) {
			// 	this.isMailValid = uni.$u.test.email(val); //val.includes('@');
			// }
		}
	}
</script>

<style scoped>
	.sign-up-container {
		padding: 30rpx;
	}

	.title {
		font-size: 36rpx;
		font-weight: bold;
		margin-bottom: 40rpx;
	}

	.register-btn {
		margin: 50rpx auto;
		width: 80%;

	}

	.register-img {
		width: 40rpx;
		margin-left: 40rpx;
	}

	.u-form-item__body__right__message {
		margin-left: 10rpx !important;
	}
</style>