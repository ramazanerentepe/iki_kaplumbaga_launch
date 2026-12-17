"""daire_param: kaplumbağayı parametrelerle verilen hızlarda daire çizdirir."""

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node


class DaireParam(Node):

    def __init__(self):
        super().__init__('daire_param')

        # Parametreler (launch dosyasından / YAML'den değiştirilebilir)
        self.declare_parameter('dogrusal_hiz', 2.0)    # m/s
        self.declare_parameter('acisal_hiz', 1.0)      # rad/s
        self.declare_parameter('yayin_frekansi', 10.0)  # Hz

        # Göreli konu adı: namespace 'kt1' ise /kt1/turtle1/cmd_vel olur
        self.yayinci = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)

        frekans = float(self.get_parameter('yayin_frekansi').value)
        self.zamanlayici = self.create_timer(1.0 / frekans, self.hareket_et)

        self.get_logger().info(
            f'Başladı: dogrusal_hiz={self.dogrusal_hiz()} '
            f'acisal_hiz={self.acisal_hiz()} frekans={frekans}')

    def dogrusal_hiz(self):
        return float(self.get_parameter('dogrusal_hiz').value)

    def acisal_hiz(self):
        return float(self.get_parameter('acisal_hiz').value)

    def hareket_et(self):
        # Parametreler her adımda okunur; 'ros2 param set' ile anında değişir
        mesaj = Twist()
        mesaj.linear.x = self.dogrusal_hiz()
        mesaj.angular.z = self.acisal_hiz()
        self.yayinci.publish(mesaj)


def main(args=None):
    rclpy.init(args=args)
    dugum = DaireParam()
    try:
        rclpy.spin(dugum)
    except KeyboardInterrupt:
        pass
    finally:
        dugum.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
