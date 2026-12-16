import os
import pymysql
from dotenv import load_dotenv
from buku import Buku

load_dotenv()


class DatabaseStorage:

    def __init__(self):
        self.__host = os.getenv("DB_HOST")
        self.__port = int(os.getenv("DB_PORT", "3306"))
        self.__user = os.getenv("DB_USER")
        self.__password = os.getenv("DB_PASSWORD")
        self.__database = os.getenv("DB_NAME")
        self.__buat_tabel()

    def __koneksi(self):
        return pymysql.connect(
            host=self.__host,
            port=self.__port,
            user=self.__user,
            password=self.__password,
            database=self.__database,
            charset="utf8mb4",
            connect_timeout=10,
        )

    def __buat_tabel(self):
        conn = self.__koneksi()
        try:
            with conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS buku (
                        kode_buku VARCHAR(50) PRIMARY KEY,
                        judul VARCHAR(255) NOT NULL,
                        penulis VARCHAR(255) NOT NULL,
                        penerbit VARCHAR(255) NOT NULL,
                        tahun_terbit INT NOT NULL
                    ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4
                """)
            conn.commit()
        finally:
            conn.close()

    def load(self) -> dict:
        data = {}
        conn = self.__koneksi()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "SELECT kode_buku, judul, penulis, penerbit, tahun_terbit FROM buku"
                )
                for kode, judul, penulis, penerbit, tahun in cur.fetchall():
                    data[kode] = Buku(kode, judul, penulis, penerbit, tahun)
        finally:
            conn.close()
        return data

    def save(self, data: dict):
        conn = self.__koneksi()
        try:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM buku")
                for buku in data.values():
                    cur.execute(
                        "INSERT INTO buku "
                        "(kode_buku, judul, penulis, penerbit, tahun_terbit) "
                        "VALUES (%s, %s, %s, %s, %s)",
                        (
                            buku.get_kode_buku(),
                            buku.get_judul(),
                            buku.get_penulis(),
                            buku.get_penerbit(),
                            buku.get_tahun_terbit(),
                        ),
                    )
            conn.commit()
        finally:
            conn.close()

    def append(self, buku: Buku):
        conn = self.__koneksi()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO buku "
                    "(kode_buku, judul, penulis, penerbit, tahun_terbit) "
                    "VALUES (%s, %s, %s, %s, %s)",
                    (
                        buku.get_kode_buku(),
                        buku.get_judul(),
                        buku.get_penulis(),
                        buku.get_penerbit(),
                        buku.get_tahun_terbit(),
                    ),
                )
            conn.commit()
        finally:
            conn.close()
