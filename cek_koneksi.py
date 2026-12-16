from database_storage import DatabaseStorage

if __name__ == "__main__":
    try:
        storage = DatabaseStorage()
        data = storage.load()
        print(f"[V] Koneksi database berhasil. Jumlah buku: {len(data)}")
    except Exception as error:
        print("[X] Koneksi database gagal:", error)
