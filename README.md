# Image Stitching Panorama menggunakan SIFT & Homography

Proyek ini merupakan implementasi dari algoritma **Scale-Invariant Feature Transform (SIFT)** untuk menggabungkan dua citra menjadi satu gambar panorama (*Image Stitching*). Proyek ini dikembangkan sebagai tugas **Final Project Mata Kuliah Visi Komputer**.

## 📌 Deskripsi Proyek
Sistem ini melakukan ekstraksi fitur secara otomatis dari dua gambar yang memiliki area tumpang tindih (*overlapping*). Dengan memanfaatkan deskriptor SIFT yang tahan terhadap perubahan skala dan rotasi, sistem mencari titik kecocokan dan melakukan transformasi geometri untuk menyambungkan kedua citra secara presisi.

### Fitur Utama:
* **Deteksi Fitur (SIFT):** Mengekstraksi keypoints yang robust terhadap perubahan sudut pandang.
* **Feature Matching (FLANN):** Mencocokkan deskriptor antar citra dengan efisiensi tinggi.
* **RANSAC Homography:** Mengestimasi matriks transformasi sambil membuang titik kecocokan yang salah (*outliers*).
* **Analisis Komparatif:** Menyertakan perbandingan waktu komputasi antara metode SIFT dan ORB sebagai nilai tambah.

## 🛠️ Persyaratan Sistem
Pastikan Anda telah menginstal pustaka berikut sebelum menjalankan kode:

```bash
pip install opencv-python numpy matplotlib
