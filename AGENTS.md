# 协作规则

## 动作前询问（强制）

在任何**写操作或命令执行**之前，必须先询问用户并获得明确同意，得到同意后才可执行。

需要先询问的动作包括：

- 创建、修改、删除、移动任何文件
- 执行任何 shell / docker / ros2 / colcon 命令
- git 操作（包括 add、commit、checkout、push 等）
- 安装或卸载依赖、修改系统或容器配置

只读操作（读文件、列目录、搜索代码、查看 git 状态与日志）无需询问，直接执行。

询问时需说明：要做什么、为什么做、影响范围；批量操作应整体说明后再询问。

常用命令模板：

```bash
# 构建整个工作空间
docker exec ros2_agv_vda5050 bash -lc 'source /opt/ros/humble/setup.bash && cd /root/ros2_ws && colcon build'
# 只构建指定包
docker exec ros2_agv_vda5050 bash -lc 'source /opt/ros/humble/setup.bash && cd /root/ros2_ws && colcon build --packages-select <pkg>'
# 运行节点
docker exec ros2_agv_vda5050 bash -lc 'source /opt/ros/humble/setup.bash && source /root/ros2_ws/install/setup.bash && ros2 run <pkg> <node>'

echo "source /root/ros2_ws/install/setup.bash" >> ~/.bashrc
```

## 开发约定

- 源码在宿主机 `ros2_ws/` 下编辑（git 追踪），构建与运行在容器内执行。
- 首次构建前需创建 `.gitignore` 排除 `ros2_ws/build/`、`ros2_ws/install/`、`ros2_ws/log/`。
- GUI 工具（rviz2、gazebo）依赖 X11 转发，需宿主机桌面会话处于活动状态。
- 板端移植前提：节点不依赖桌面组件，依赖写入 `package.xml`，注意 x86 → ARM 与 ROS 版本一致性。
- **目标板兼容约束（强制）**：目标板 x3（Jetson Nano）为 ROS2 **Foxy** + Python 3.8.10，练习容器为 Humble + Python 3.10.12。节点代码必须使用 Foxy 兼容的 API 与 Python 3.8 语法，不使用 Humble 独有特性（如部分新增的 executor/参数/时间相关 API），每写一个特性前先确认 Foxy 是否支持。

## 提交前检查（强制）

每次提交前：

1. 检查工作区未跟踪文件里是否有"应忽略"类型（构建产物、缓存、临时文件、大体积二进制等）；
2. 若没有需要忽略的文件，可直接提交；
3. 若有，先询问用户是否将其加入 `.gitignore`，得到答复后再提交。

## 文档分工

- `docs/requirement.md`：需求与验收标准（做什么、不做什么）。
- `docs/interface.md`：对外契约——ROS2 话题/消息类型、VDA5050 MQTT 主题、点位坐标；未确认项标"待确认"。
- `docs/design.md`：内部设计——节点划分、数据流、状态机、动作映射（开始设计时创建）。
- `docs/开发信息记录.md`：环境事实、版本、关键决策及原因、踩坑记录、待补充信息清单。
- 判断原则：对外约定进 `interface.md`，自身设计进 `design.md`，事实与过程进开发信息记录；拿不准的先记开发信息记录，成熟后再上移。

## 提醒与教学职责

用户是 AI 协作开发与项目流程的新手，需持续教学：

- 关键操作要解释"为什么这么做"及其在项目流程中的位置，而不只是执行。
- 每个里程碑开始/结束时，主动核对"待补充信息清单"，提醒缺失信息。
- 代码出现魔法值（topic 名、坐标、ID、超时时间等）时，提醒归档到 interface/design 文档。
- 适时讲解：git 提交粒度、文档更新时机、测试与验收的意义、里程碑拆解方法。