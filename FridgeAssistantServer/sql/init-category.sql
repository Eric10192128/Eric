/*
 Navicat Premium Data Transfer

 Source Server         : 106.15.251.202
 Source Server Type    : MySQL
 Source Server Version : 80026
 Source Host           : 106.15.251.202:3306
 Source Schema         : fridgeassistant

 Target Server Type    : MySQL
 Target Server Version : 80026
 File Encoding         : 65001

 Date: 13/11/2025 10:32:06
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for category
-- ----------------------------
DROP TABLE IF EXISTS `category`;
CREATE TABLE `category`  (
  `id` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '主键ID',
  `name` varchar(100) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL COMMENT '名称',
  `orderNo` int NULL DEFAULT NULL COMMENT '排序号',
  `create_time` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间（默认当前时间）',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_0900_ai_ci COMMENT = '冰箱层级信息表' ROW_FORMAT = DYNAMIC;

-- ----------------------------
-- Records of category
-- ----------------------------
INSERT INTO `category` VALUES ('05dcb205-a649-11f0-b6c4-00163e00cd49', 'other', 7, '2025-10-11 10:21:40');
INSERT INTO `category` VALUES ('d6b29bc7-a648-11f0-b6c4-00163e00cd49', 'vegetable', 1, '2025-10-11 10:20:21');
INSERT INTO `category` VALUES ('e244e0d9-a648-11f0-b6c4-00163e00cd49', 'meat', 2, '2025-10-11 10:20:41');
INSERT INTO `category` VALUES ('e8de0690-a648-11f0-b6c4-00163e00cd49', 'egg', 3, '2025-10-11 10:20:52');
INSERT INTO `category` VALUES ('ee2a0ec3-a648-11f0-b6c4-00163e00cd49', 'fish', 4, '2025-10-11 10:21:01');
INSERT INTO `category` VALUES ('f4a84ac3-a648-11f0-b6c4-00163e00cd49', 'milk', 5, '2025-10-11 10:21:12');
INSERT INTO `category` VALUES ('fb40624c-a648-11f0-b6c4-00163e00cd49', 'drink', 6, '2025-10-11 10:21:23');

SET FOREIGN_KEY_CHECKS = 1;
