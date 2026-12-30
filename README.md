# Anggota Kelompok

- Reyhand Shevanco      — NIM: 123430114 — Peran: Perakitan rangkaian Arduino Uno + DHT11, konfigurasi ROS 2 Lyrical (Pixi), dan pengujian `dht_publisher`
- M Fadhil Ananta Putra — NIM: 123430085 — Peran: Pengembangan package `medis_dht_system`, logika `medical_monitor_subscriber`, dan integrasi Serial `COM15`
- Suci Aulia Rahmi      — NIM: 123430092 — Peran: Pengujian skenario ambang batas medis, visualisasi `rqt_graph`, dokumentasi, dan publikasi GitHub Pages

## Dokumentasi UAS Sistem Robot Medis — Monitoring Suhu & Kelembapan Ruang Medis (ROS 2 + Arduino Uno)

> **Akses Web Dokumentasi Utama (GitHub Pages)**: **https://fadhil085.github.io/ROS2-Robotika-Pemantauan-Suhu-dan-Kelembapan/**
>
> **[Buka Web Dokumentasi UAS] : **https://github.com/Fadhil085/ROS2-Robotika-Pemantauan-Suhu-dan-Kelembapan/commit/cc956e23e91a2d1f60db9aa797e0d81b6583f573**

---

## Tentang Projek

**Sistem Monitoring & Peringatan Dini Suhu Ruang Medis (DHT11)** berbasis **ROS 2 Lyrical** yang memadukan mikrokontroler **Arduino Uno** dan sensor **DHT11** pada Windows (Pixi). Sistem ini memantau suhu dan kelembapan ruang medis secara *real-time* melalui komunikasi USB Serial (`COM15`, `9600` baud), dilengkapi evaluasi ambang batas aman medis serta alarm peringatan otomatis (`winsound.Beep`).

![Ilustrasi Rangkaian Arduino](https://github.com/Fadhil085/ROS2-Robotika-Pemantauan-Suhu-dan-Kelembapan/blob/main/images/Rangkaian_Arduino_2.png?raw=true)

## Arsitektur Komunikasi ROS 2

Sistem terdiri dari 2 node aktif dan 1 topik utama (package Python: `medis_dht_system`):

| Komponen | Jenis | Peran | Topik / Jalur Terkait |
| :--- | :--- | :--- | :--- |
| Arduino Uno + DHT11 | Input Device | Membaca suhu & kelembapan, mengirim format CSV (`suhu,kelembapan`) | USB Serial (`COM15`, `9600` baud) |
| `/dht_sensor_publisher` | Node (Publisher) | Membaca data serial menggunakan `pyserial` dan mempublikasikannya | Publish ke `/medical_env/dht_data` (`std_msgs/msg/String`) |
| `/medical_monitor_subscriber` | Node (Subscriber & Output) | Menganalisis ambang batas aman medis, menampilkan status di layar, dan membunyikan alarm `winsound.Beep` | Subscribe `/medical_env/dht_data` |

## Konfigurasi Hardware (Arduino Uno + DHT11)

| Pin Sensor DHT11 (Modul 3-Pin) | Pin Arduino Uno | Fungsi |
| :--- | :--- | :--- |
| `VCC` / `+` | `5V` | Catu daya sensor DHT11 |
| `DATA` / `OUT` / `S` | `Digital Pin 2` | Jalur pembacaan data suhu & kelembapan |
| `GND` / `-` | `GND` | Ground rangkaian |

## Logika Ambang Batas & Respon Output

| Parameter Lingkungan | Rentang Nilai Sensor | Status Sistem | Respon Output Device (Layar & Alarm) |
| :--- | :--- | :--- | :--- |
| Suhu & Kelembapan Normal | `20.0 – 30.0 °C` & `<= 75.0 %` | `[OK] KONDISI NORMAL & STABIL` | Menampilkan nilai real-time di layar, monitoring berlanjut tanpa alarm |
| Suhu Terlalu Tinggi | `> 30.0 °C` | `[!] PERINGATAN MEDIS [!]` | Peringatan Aktifkan Pendingin! + alarm suara `winsound.Beep(1000, 300)` |
| Suhu Terlalu Rendah | `< 20.0 °C` | `[!] PERINGATAN MEDIS [!]` | Peringatan Aktifkan Pemanas! + alarm suara `winsound.Beep(1000, 300)` |
| Kelembapan Terlalu Tinggi | `> 75.0 %` | `[!] PERINGATAN MEDIS [!]` | Peringatan Risiko Kontaminasi/Jamur! + alarm suara `winsound.Beep(1000, 300)` |

## Isi Repository

```text
.
├── README.md        # Ringkasan & tautan utama menuju web dokumentasi
├── index.html       # Halaman utama web dokumentasi UAS
├── style.css        # Styling responsif & pop-up Lightbox
└── images/          # Dokumentasi visual (rangkaian, wiring, CMD, tree, rqt_graph, kendala)
