# Deteksi Rambu Lalu Lintas dengan YOLO 🚦

Proyek ini adalah implementasi sistem deteksi rambu lalu lintas secara *real-time* menggunakan model YOLO (*You Only Look Once*). Sistem ini dirancang untuk dapat mengidentifikasi berbagai jenis rambu lalu lintas dari gambar, video, atau input kamera secara langsung dengan cepat dan akurat.


*(Tips: Ganti tag di atas dengan screenshot atau GIF demo proyek Anda agar lebih menarik!)*

---

## ✨ Fitur Utama

* **Deteksi Real-Time**: Mampu mendeteksi rambu lalu lintas dari sumber video atau webcam dengan *framerate* yang tinggi.
* **Akurasi Tinggi**: Dibangun menggunakan arsitektur YOLO yang dikenal memiliki keseimbangan yang baik antara kecepatan dan akurat.
* **Fleksibel**: Dapat digunakan untuk mendeteksi objek pada gambar statis (`.jpg`, `.png`) maupun file video (`.mp4`).
* **Mudah Digunakan**: Cukup jalankan satu perintah untuk memulai deteksi pada sumber yang Anda inginkan.

---

## 🛠️ Teknologi yang Digunakan

* **Python 3.8+**
* **PyTorch**: Sebagai framework utama untuk model deep learning.
* **OpenCV**: Untuk pemrosesan gambar dan video.
* **YOLOv5 / YOLOv8** `[SESUAIKAN]`: Versi spesifik dari model YOLO yang digunakan.
* **Roboflow / LabelImg**: Untuk anotasi dan manajemen dataset. `[SESUAIKAN]`

---

## 🚀 Instalasi dan Konfigurasi

Ikuti langkah-langkah berikut untuk menjalankan proyek ini di komputer Anda.

1.  **Clone Repositori**
    ```bash
    git clone [https://github.com/RaihanSabil/Deteksi-Rambu-Lalu-Lintas-Dengan-YOLO.git](https://github.com/RaihanSabil/Deteksi-Rambu-Lalu-Lintas-Dengan-YOLO.git)
    cd Deteksi-Rambu-Lalu-Lintas-Dengan-YOLO
    ```

2.  **(Rekomendasi) Buat Virtual Environment**
    ```bash
    python -m venv venv
    source venv/bin/activate  # Untuk Windows: venv\Scripts\activate
    ```

3.  **Install Dependensi**
    Pastikan Anda memiliki file `requirements.txt` dalam proyek Anda.
    ```bash
    pip install -r requirements.txt
    ```
    *(Jika Anda belum punya `requirements.txt`, Anda bisa membuatnya dengan `pip freeze > requirements.txt` setelah menginstall semua library yang diperlukan).*

---

## 🖼️ Cara Penggunaan

Setelah instalasi selesai, Anda dapat menjalankan skrip deteksi dengan perintah di bawah ini. Pastikan Anda sudah meletakkan bobot model (file `.pt` atau `.weights`) di direktori yang benar.

* **Deteksi pada Gambar:**
    ```bash
    python detect.py --source path/ke/gambar/anda.jpg
    ```

* **Deteksi pada Video:**
    ```bash
    python detect.py --source path/ke/video/anda.mp4
    ```

* **Deteksi menggunakan Webcam (Real-Time):**
    ```bash
    python detect.py --source 0
    ```
    `[SESUAIKAN]` *Ganti `detect.py` jika nama file utama Anda berbeda.*

Hasil deteksi akan secara otomatis disimpan di direktori `runs/detect/exp`.

---

## 📊 Dataset

Dataset yang digunakan untuk melatih model ini berisi `[SESUAIKAN: contoh: 1500]` gambar dengan `[SESUAIKAN: contoh: 5]` kelas rambu lalu lintas, yaitu:
* Dilarang Parkir
* Dilarang Stop
* Perintah Berhenti
* Kecepatan Maksimum
* `[SESUAIKAN: Tambahkan atau ubah sesuai kelas pada model Anda]`

Dataset ini diperoleh dari `[SESUAIKAN: contoh: Kaggle / Roboflow / Koleksi pribadi]` dan telah melalui proses augmentasi untuk meningkatkan ketahanan model.

---

## 🤝 Kontribusi

Kontribusi dalam bentuk *pull request*, *issue*, atau saran sangat kami hargai. Silakan buat *fork* dari repositori ini dan ajukan *pull request* Anda.

1.  Fork repositori ini.
2.  Buat branch baru (`git checkout -b fitur-baru`).
3.  Lakukan perubahan dan commit (`git commit -m 'Menambahkan fitur baru'`).
4.  Push ke branch (`git push origin fitur-baru`).
5.  Buka Pull Request.

---

## 📜 Lisensi

Proyek ini dilisensikan di bawah **MIT License**. Lihat file `LICENSE` untuk detail lebih lanjut.
