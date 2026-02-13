import cv2
import numpy as np
import matplotlib.pyplot as plt
import time

def generate_panorama():
    # 1. Load Gambar (Gunakan foto dengan area overlap 30-50%) [cite: 21]
    img_right_raw = cv2.imread('1.jpeg')
    img_left_raw = cv2.imread('2.jpeg')

    if img_right_raw is None or img_left_raw is None:
        print("Error: Pastikan file '1.jpeg' dan '2.jpeg' ada di folder yang sama dengan script.")
        return

    # Resize untuk efisiensi komputasi dan visualisasi
    img_right = cv2.resize(img_right_raw, (0,0), fx=0.5, fy=0.5)
    img_left = cv2.resize(img_left_raw, (0,0), fx=0.5, fy=0.5)

    gray_right = cv2.cvtColor(img_right, cv2.COLOR_BGR2GRAY)
    gray_left = cv2.cvtColor(img_left, cv2.COLOR_BGR2GRAY)

    # --- BAGIAN 1: IMPLEMENTASI SIFT (KOMPONEN UTAMA)  ---
    print("Memproses SIFT...")
    start_sift = time.time()
    sift = cv2.SIFT_create()
    kp1, des1 = sift.detectAndCompute(gray_right, None)
    kp2, des2 = sift.detectAndCompute(gray_left, None)
    end_sift = time.time()

    # Visualisasi Deteksi Keypoints [cite: 25, 36]
    img_sift_keypoints = cv2.drawKeypoints(img_right, kp1, None, 
                                           flags=cv2.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    # Matching menggunakan FLANN Matcher
    flann = cv2.FlannBasedMatcher(dict(algorithm=1, trees=5), dict(checks=50))
    matches = flann.knnMatch(des1, des2, k=2)

    # Rasio Test (Lowe's Ratio) untuk akurasi matching
    good_matches = [m for m, n in matches if m.distance < 0.7 * n.distance]
    
    # Visualisasi Feature Matching (50 terbaik) [cite: 25, 36]
    img_sift_matches = cv2.drawMatches(img_right, kp1, img_left, kp2, good_matches[:50], None, flags=2)

    # --- BAGIAN 2: PERBANDINGAN ORB (NILAI TAMBAH)  ---
    print("Memproses ORB untuk perbandingan...")
    start_orb = time.time()
    orb = cv2.ORB_create(nfeatures=2000)
    kp_orb, _ = orb.detectAndCompute(gray_right, None)
    end_orb = time.time()
    img_orb_keypoints = cv2.drawKeypoints(img_right, kp_orb, None, color=(0,255,0))

    # --- BAGIAN 3: IMAGE STITCHING (HOMOGRAPHY & WARPING) ---
    if len(good_matches) > 4:
        # Mengambil koordinat titik yang cocok
        src_pts = np.float32([kp1[m.queryIdx].pt for m in good_matches]).reshape(-1, 1, 2)
        dst_pts = np.float32([kp2[m.trainIdx].pt for m in good_matches]).reshape(-1, 1, 2)
        
        # Mencari matriks Homography dengan RANSAC
        H, _ = cv2.findHomography(src_pts, dst_pts, cv2.RANSAC, 5.0)

        # Melakukan Warping Perspective
        width = img_right.shape[1] + img_left.shape[1]
        height = img_right.shape[0]
        result = cv2.warpPerspective(img_right, H, (width, height))
        
        # Menggabungkan gambar kiri ke hasil warping
        result[0:img_left.shape[0], 0:img_left.shape[1]] = img_left
    else:
        result = None
        print("Gagal: Fitur tidak cukup untuk stitching.")

    # --- VISUALISASI HASIL AKHIR ---
    plt.figure(figsize=(16, 10))

    # Subplot 1: Deteksi Keypoint SIFT
    plt.subplot(221), plt.imshow(cv2.cvtColor(img_sift_keypoints, cv2.COLOR_BGR2RGB))
    plt.title(f'SIFT Keypoints (Waktu: {end_sift-start_sift:.4f}s)'), plt.axis('off')

    # Subplot 2: Deteksi Keypoint ORB (Perbandingan)
    plt.subplot(222), plt.imshow(cv2.cvtColor(img_orb_keypoints, cv2.COLOR_BGR2RGB))
    plt.title(f'ORB Keypoints (Waktu: {end_orb-start_orb:.4f}s)'), plt.axis('off')

    # Subplot 3: Feature Matching SIFT
    plt.subplot(223), plt.imshow(cv2.cvtColor(img_sift_matches, cv2.COLOR_BGR2RGB))
    plt.title(f'SIFT Matching ({len(good_matches)} Matches)'), plt.axis('off')

    # Subplot 4: Hasil Panorama
    if result is not None:
        plt.subplot(224), plt.imshow(cv2.cvtColor(result, cv2.COLOR_BGR2RGB))
        plt.title('Hasil Akhir Panorama'), plt.axis('off')

    plt.tight_layout()
    plt.show()

    # Simpan luaran wajib [cite: 23, 25]
    if result is not None:
        cv2.imwrite('hasil_panorama.jpg', result)
    cv2.imwrite('visualisasi_keypoints.jpg', img_sift_keypoints)
    cv2.imwrite('visualisasi_matching.jpg', img_sift_matches)
    print("Proses selesai. Gambar hasil telah disimpan.")

if __name__ == "__main__":
    generate_panorama()