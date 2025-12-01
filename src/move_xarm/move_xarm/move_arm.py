
#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from trajectory_msgs.msg import JointTrajectory, JointTrajectoryPoint

 
class XArmController(Node):
    def __init__(self):
        super().__init__('xarm6_controller_py')
        self.publisher_ = self.create_publisher(JointTrajectory, '/xarm6_traj_controller/joint_trajectory', 10)
        timer_period = 3.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.joint_names = ['joint1', 'joint2', 'joint3', 'joint4', 'joint5', 'joint6']
        self.target_positions = [
            [0.0, 0.0, 0.0, 0.0, -1.7, 0.0],
            [0.0, 0.0, -1.6, 0.0, -1.7, 0.0],
            [4.0, 0.0, -1.0, 0.0, -0.8, 0.0]
        ]
        self.contador_posicoes = 0

 
    def timer_callback(self):
        # 1. Seleciona a pose correta da lista
        position_actualy = self.target_positions[self.contador_posicoes]

        msg = JointTrajectory()
        msg.joint_names = self.joint_names
        point = JointTrajectoryPoint()
        
        # 2. Atribui a pose correta (lista de floats) ao campo positions
        point.positions = position_actualy
        
        point.time_from_start.sec = 2
        point.time_from_start.nanosec = 0
        msg.points.append(point)
 
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publicando comando para a pose: {position_actualy}')

        # 3. Atualiza o contador corretamente usando o tamanho da lista
        self.contador_posicoes = (self.contador_posicoes + 1) % len(self.target_positions)
 
def main(args=None):
    rclpy.init(args=args)
    xarm_controller = XArmController()
    rclpy.spin(xarm_controller)
    xarm_controller.destroy_node()
    rclpy.shutdown()
 
if __name__ == '__main__':
    main()