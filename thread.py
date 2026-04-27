import threading 
import time

def worker(n):
    """Fungsi sederhana yang akan dijalankan oleh thread"""
    print(f"Thread {n}: Memulai")
    time.sleep(2) # Simulasi tugas I/O (misal: download file)
    print(f"Thread {n}: Selesai")

if __name__ == "__main__":
    # 1. Inisialisasi daftar untuk menampung thread
    threads = []
    
    print("Program Utama: Memulai pembuatan thread...")

    # 2. Membuat dan menjalankan 5 thread
    for i in range(5):
        t = threading.Thread(target=worker, args=(i,))
        threads.append(t)
        t.start() # Memulai eksekusi thread secara konkuren

    # 3. Menunggu semua thread selesai (Join)
    for t in threads:
        t.join() 

    print("Program Utama: Semua thread telah selesai dikerjakan")