📌 Deskripsi Proyek
Sistem ini mengimplementasikan alur deteksi dan pencocokan fitur secara manual untuk menggabungkan dua gambar yang memiliki area tumpang tindih (overlap). Komponen utama yang digunakan adalah:
+2


SIFT (Scale-Invariant Feature Transform): Untuk ekstraksi keypoints dan descriptors yang tahan terhadap perubahan skala dan rotasi.
+2

FLANN Matcher: Untuk melakukan feature matching secara efisien.

RANSAC Homography: Untuk mengestimasi matriks transformasi dan membuang kecocokan fitur yang salah (outliers).


ORB (Oriented FAST and Rotated BRIEF): Sebagai pembanding performa terhadap SIFT.
+1

🛠️ Persyaratan Teknis
Proyek ini menggunakan bahasa pemrograman Python dengan beberapa pustaka utama:


OpenCV (Library visi komputer utama) 


NumPy (Komputasi matriks/array) 


Matplotlib (Visualisasi hasil) 

Instalasi
Instal pustaka yang diperlukan menggunakan pip:

Bash
pip install opencv-python numpy matplotlib
🚀 Cara Menjalankan
Pastikan Anda memiliki dua gambar bernama 1.jpeg dan 2.jpeg di direktori yang sama dengan skrip.

Jalankan file Python:

Bash
python imageStitching.py
