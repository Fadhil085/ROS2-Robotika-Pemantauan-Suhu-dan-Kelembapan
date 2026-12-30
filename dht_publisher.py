import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import serial
import time


class DhtSensorPublisher(Node):
    def __init__(self):
        super().__init__('dht_sensor_publisher')
        self.publisher_ = self.create_publisher(String, '/medical_env/dht_data', 10)

        # Port COM Arduino Uno (default COM15, bisa diubah lewat parameter saat run)
        self.declare_parameter('serial_port', 'COM15')
        self.declare_parameter('baud_rate', 9600)

        port = self.get_parameter('serial_port').get_parameter_value().string_value
        baud = self.get_parameter('baud_rate').get_parameter_value().integer_value

        try:
            self.ser = serial.Serial(port, baud, timeout=1)
            time.sleep(2)  # Tunggu Arduino selesai reset setelah koneksi serial
            self.get_logger().info(f'Terhubung ke Arduino Uno di {port} ({baud} baud)')
        except serial.SerialException as e:
            self.get_logger().error(
                f'Gagal membuka port {port}: {e}. '
                'Pastikan Arduino terpasang di COM15 dan Serial Monitor Arduino IDE sudah ditutup.'
            )
            raise e

        # Timer untuk membaca data serial setiap 0.5 detik
        self.timer = self.create_timer(0.5, self.read_and_publish)

    def read_and_publish(self):
        if self.ser.in_waiting > 0:
            try:
                line = self.ser.readline().decode('utf-8', errors='ignore').strip()
                if not line or line == 'ERROR':
                    self.get_logger().warn('Gagal membaca sensor DHT11 (ERROR/kosong)')
                    return

                # Validasi format "suhu,kelembapan" (contoh: 28.50,65.00)
                parts = line.split(',')
                if len(parts) == 2:
                    float(parts[0])
                    float(parts[1])
                    msg = String()
                    msg.data = line
                    self.publisher_.publish(msg)
                    self.get_logger().info(
                        f'Publish -> Suhu: {parts[0]} C | Kelembapan: {parts[1]} %'
                    )
            except ValueError:
                self.get_logger().warn(f'Format data tidak valid: {line}')


def main(args=None):
    rclpy.init(args=args)
    node = DhtSensorPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        if hasattr(node, 'ser') and node.ser.is_open:
            node.ser.close()
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
