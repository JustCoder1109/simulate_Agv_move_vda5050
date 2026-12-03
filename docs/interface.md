# 接口契约

> 原则：一个接口一行；未确认项标注"待确认"，确认后补全并注明来源/日期。
> 本文件记录"与外界打交道的约定"，我们自己的内部设计放 `design.md`。
> 协议依据：`docs/VDA5050_CN_20220927.pdf`（VDA5050 v2.0 中文版）。

## 1. VDA5050 协议 v2.0（传输层 MQTT，MQTT 版本待确认）

### Topic 命名格式（规范 6.3）

`interfaceName/majorVersion/manufacturer/serialNumber/topic`

规范示例：`uagv/v2/KIT/0001/order`。注：协议对 topic 结构无严格定义，此结构是本地 broker 的建议形式；云 broker 可能强制不同的结构。

| 项 | 值 | 状态 |
|---|---|---|
| broker 地址 | 待确认（是否本机 mosquitto） | ⏳ |
| MQTT 版本 | 待确认（规范最低要求 3.1.1） | ⏳ |
| interfaceName | 待确认（规范示例：uagv） | ⏳ |
| majorVersion | v2 | ✅ |
| manufacturer | 待确认 | ⏳ |
| serialNumber | 待确认 | ⏳ |

### 消息主题与 QoS（规范 6.2、6.5）

| 主题 | 方向（AGV 角度） | QoS | 必需性 | 用途 | 状态 |
|---|---|---|---|---|---|
| order | 接收 | 0 | 必须 | 订单（节点/边/动作）下发 | schema 待获取 |
| instantActions | 接收 | 0（据 6.2 "等 topic"） | 必须 | 即时动作（如 cancelOrder） | 待确认动作范围 |
| state | 发送 | 0 | 必须 | AGV 状态上报（位置/节点状态/动作状态/错误） | 上报频率待确认 |
| factsheet | 发送 | 0 | 必须 | AGV 能力与配置 | 内容待确认 |
| connection | 发送 | 1 | 必须 | 在线状态/断连检测（含遗嘱消息，6.14） | 周期待确认 |
| visualization | 发送（可选） | 0 | 可选 | 高频位置可视化（AGV→可视化系统） | 本项目暂无可视化系统，可不实现 |

### 消息公共头（规范 6.4）

每条 JSON 消息都带有 header 字段（header 本身不是 JSON 对象）：

| 字段 | 类型 | 说明 |
|---|---|---|
| headerId | uint32 | 每个 topic 独立维护，每发一条递增 1（收到的不递增） |
| timestamp | string | ISO 8601 UTC，如 `2017-04-15T11:40:03.12Z` |
| version | string | 协议版本 [Major].[Minor].[Patch]，本项目为 `2.0.0` |
| manufacturer | string | AGV 制造商（取值待确认） |
| serialNumber | string | AGV 序列号（取值待确认） |

## 2. ROS2 内部接口（与既有移动节点对接）

| 话题/服务 | 消息类型 | 方向 | 用途 | 状态 |
|---|---|---|---|---|
| 待确认 | 待确认 | 下发 | 移动指令（目标点/路径） | ⏳ |
| 待确认 | 待确认 | 订阅 | 移动反馈（到达/失败） | ⏳ |

## 3. 地图与点位

| 点位 | x | y | theta（rad） | 状态 |
|---|---|---|---|---|
| start | 待确认 | 待确认 | 待确认 | ⏳ |
| station_1（取货） | 待确认 | 待确认 | 待确认 | ⏳ |
| corner_1 | 待确认 | 待确认 | 待确认 | ⏳ |
| station_2（放货） | 待确认 | 待确认 | 待确认 | ⏳ |
| end | 待确认 | 待确认 | 待确认 | ⏳ |

- mapId：待确认
- 坐标系：待确认（ROS2 map 坐标系 / 车体坐标系）
