import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import winsound


class MedicalMonitorSubscriber(Node):
    def __init__(self):
        super().__init__('medical_monitor_subscriber')
        self.subscription = self.create_subscription(
            String,
            '/medical_env/dht_data',
            self.listener_callback,
            10
        )

        # Ambang batas aman ruang medis / penyimpanan obat
        self.suhu_min = 20.0
        self.suhu_max = 30.0
        self.kelembapan_max = 75.0

        self.get_logger().info('Medical Monitor Subscriber aktif. Menunggu data dari DHT11...')

    def listener_callback(self, msg):
        try:
            suhu_str, hum_str = msg.data.split(',')
            suhu = float(suhu_str)
            kelembapan = float(hum_str)

            peringatan = []
            if suhu > self.suhu_max:
                peringatan.append('SUHU TERLALU TINGGI (Aktifkan Pendingin!)')
            elif suhu < self.suhu_min:
                peringatan.append('SUHU TERLALU RENDAH (Aktifkan Pemanas!)')

            if kelembapan > self.kelembapan_max:
                peringatan.append('KELEMBAPAN TINGGI (Risiko Kontaminasi/Jamur!)')

            print('\n' + '=' * 55)
            print('   SISTEM MONITORING RUANG MEDIS (ROS 2 LYRICAL)')
            print('=' * 55)
            print(f'  Suhu Ruangan : {suhu:.1f} C  (Aman: {self.suhu_min}-{self.suhu_max} C)')
            print(f'  Kelembapan   : {kelembapan:.1f} %   (Maks: {self.kelembapan_max} %)')

            if peringatan:
                print('  STATUS       : [!] PERINGATAN MEDIS [!]')
                for p in peringatan:
                    print(f'  TINDAKAN     : -> {p}')
                # Bunyikan alarm beep di Windows (frekuensi 1000Hz, durasi 300ms)
                winsound.Beep(1000, 300)
            else:
                print('  STATUS       : [OK] KONDISI NORMAL & STABIL')
                print('  TINDAKAN     : -> Monitoring Berlanjut')
            print('=' * 55)

        except ValueError:
            self.get_logger().warn(f'Data rusak diterima: {msg.data}')


def main(args=None):
    rclpy.init(args=args)
    node = MedicalMonitorSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
