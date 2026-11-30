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
- 板端移植前提：节点不依赖桌面组件，依赖写入 `package.xml`，注意 x86 → ARM 与 Humble 版本一致性。