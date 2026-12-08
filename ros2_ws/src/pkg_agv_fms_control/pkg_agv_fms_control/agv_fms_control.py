import rclpy
from rclpy.node import Node
from rclpy.executors import ExternalShutdownException

from pkg_agv_fms_control.protocol.vda_2_0_0.vda5050_connection import Connection, ConnectionState

class AgvFms(Node):

    def __init__(self, agv_id):
        super().__init__(agv_id)
        self.connection = Connection(
            header_id=0,
            timestamp="2023-04-05T12:34:56Z",
            version="2.0.0",
            manufacturer="ACME Corp",
            serial_number="0079",
            connection_state=ConnectionState.ONLINE
        )

        self.get_logger().info(str(self.connection.to_dict()))


def main(args=None):
    rclpy.init(args=args)
    node_agv = AgvFms("agv_001")
    try:
        rclpy.spin(node_agv)
    except KeyboardInterrupt:
        pass
    except ExternalShutdownException:
        pass
    finally:
        node_agv.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()