# 内部设计

> 记录本项目的内部设计决策：节点划分、模块结构、数据流、状态机、动作映射。
> 对外契约（话题名、消息字段、点位坐标）见 `interface.md`；过程性事实与待确认项见 `开发信息记录.md`。
> 本文件先建骨架，随开发逐节填充；决策变更时同步更新这里。

## 1. 节点划分

| 节点 | 包 | 职责 |
|---|---|---|
| `agv_fms_control` | `pkg_agv_fms_control` | AGV 主控：VDA5050 MQTT 收发 + 订单执行 + 运动指令下发 |

（待补充：是否拆分子节点、与既有移动节点的进程关系）

## 2. 模块结构

```text
pkg_agv_fms_control/
├── package.xml / setup.py
├── pkg_agv_fms_control/
│   ├── agv_fms_control.py      # 节点入口（组装各模块）
│   └── protocol/
│       └── vda_2_0_0/          # VDA5050 v2.0 消息模型（纯数据结构，不依赖 MQTT）
│           ├── vda5050_common.py       # 公共 header（规范 6.4）、时间戳等工具
│           ├── vda5050_connection.py   # connection 主题（6.5）
│           ├── vda5050_order.py        # order 主题（6.6，待建）
│           ├── vda5050_instant_actions.py  # instantActions（待建）
│           ├── vda5050_state.py        # state 主题（6.10，待建）
│           └── vda5050_factsheet.py    # factsheet 主题（待建）
└── test/
```

设计决策：

- 每个主题一个文件，公共字段集中在 `common`；
- 消息类为纯协议 DTO：JSON 键名直接用驼峰、与协议字段一一对应，提供 `to_dict()` / `from_dict()`；
- 代码须 Foxy + Python 3.8 兼容（见 AGENTS.md 强制约束）。

## 3. 数据流

```text
FMS ──MQTT(order / instantActions)──> agv_fms_control ──ROS2 话题──> 移动/动作节点
                                          │  ▲
                                          │  └──ROS2 反馈──── 移动/动作节点
                                          ▼
                 FMS <──MQTT(state / connection / factsheet)── agv_fms_control
```

（待补充：ROS2 侧具体话题与消息类型 → 已列 `interface.md` 待确认项）

## 4. 订单执行状态机

（待补充：order 接收 → 节点/边逐段执行 → actionStates 更新 → state 上报的完整状态定义）

初步概念：`IDLE → 接收订单 → 执行中（逐 node/edge/action）→ 完成/失败 → 等待新订单`。

## 5. 动作映射

（待补充）：VDA5050 `actionType`（拾取/放置等）→ AGV 侧 ROS2 执行接口。

| actionType（VDA5050） | 参数 | 对应 ROS2 接口 | 状态 |
|---|---|---|---|
| 待确认 | 待确认 | 待确认 | 待确认 |

## 6. 并发/执行模型

（待补充：rclpy 主循环与 MQTT 收发的线程划分、消息队列、重连策略）

## 7. 开放问题

- 见 `开发信息记录.md` 的"待补充信息清单"。
