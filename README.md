# Perbandingan Asyncio vs Multiprocessing  
## Python 3.14 Free-Threaded

Pengujian dilakukan menggunakan dua metode paralelisme untuk mengambil data JSON dari endpoint:

Endpoint:
https://jsonplaceholder.typicode.com/todos/1


Jumlah request: **10 kali permintaan paralel**

---

## 🔹 Hasil Pengujian
```
| Metode              | Waktu Eksekusi |
|---------------------|----------------|
| **Asyncio (aiohttp)**   | 1.4532 detik |
| **Multiprocessing**     | 2.3138 detik |
```
---

## 📌 Kesimpulan

Pada Python **3.14 Free-Threaded**, metode **Asyncio** jauh lebih cepat untuk operasi **I/O-bound** seperti HTTP request karena tidak ada blocking pada thread dan tidak perlu membuat banyak process.  
Sementara itu, **Multiprocessing** lebih lambat karena memiliki overhead besar dalam pembuatan dan koordinasi proses walaupun Python 3.14 free-threaded mendukung thread tanpa GIL.

Untuk kasus pengambilan data HTTP seperti ini, **Async lebih efisien, lebih ringan, dan lebih cepat dibanding multiprocessing.**
