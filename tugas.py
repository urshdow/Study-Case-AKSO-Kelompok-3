"""Modul tugas proyek SO. Fungsi di file ini di-import oleh process worker."""
import hashlib
import random
import urllib.request


# ================= W1: unduh satu file =================
def unduh(i, port):
    """Unduh file ke-i dari server lokal, kembalikan hash SHA-256 isinya."""
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/file/{i}", timeout=60) as resp:
        data = resp.read()
    return hashlib.sha256(data).hexdigest()


# ================= W2: olah satu gambar =================
def buat_gambar(i, seed, sisi):
    """ Gambar RGB sintetis yang deterministik: list baris berisi tuple (r, g, b)."""
    rng = random.Random(seed * 100_003 + i)
    cx, cy = rng.randrange(sisi), rng.randrange(sisi)
    skala = 255 / sisi
    gambar = []
    for y in range(sisi):
        baris = []
        for x in range(sisi):
            v = max(0, 255 - int((abs(x - cx) + abs(y - cy)) * skala))
            baris.append(((v + rng.randrange(48)) % 256,
                          (v // 2 + rng.randrange(48)) % 256,
                          (255 - v + rng.randrange(48)) % 256))
        gambar.append(baris)
    return gambar


def grayscale(gambar):
    """Ubah gambar RGB menjadi grayscale (list baris berisi int 0-255)."""
    hasil = []
    for baris in gambar:
        baris_baru = []
        for r, g, b in baris:
            abu = int(0.299 * r + 0.587 * g + 0.114 * b)
            baris_baru.append(abu)
        hasil.append(baris_baru)
    return hasil

def operasi_tambahan(gray):
    """[TODO] Satu operasi dari menu (blur 3x3, Sobel, median 3x3, ekualisasi histogram, atau usulan sendiri).
Masukan dan keluaran: list baris berisi int 0-255 dengan ukuran sama."""
    """Blur rata-rata 3x3."""
    tinggi = len(gray)
    lebar = len(gray[0]) if tinggi > 0 else 0
    hasil = [baris[:] for baris in gray]
    for y in range(1, tinggi - 1):
        for x in range(1, lebar - 1):
            total = 0
            for dy in (-1, 0, 1):
                for dx in (-1, 0, 1):
                    total += gray[y + dy][x + dx]
            hasil[y][x] = total // 9
    return hasil


def threshold(gray, ambang):
    """[TODO] Ubah setiap piksel menjadi 0 atau 255 berdasarkan ambang."""
    hasil = []
    for baris in gray:
        baris_baru = []
        for piksel in baris:
            baris_baru.append(255 if piksel >= ambang else 0)
        hasil.append(baris_baru)
    return hasil

def olah_gambar(i, seed, sisi, ambang):
    """[DISEDIAKAN] Pipeline lengkap W2. Mengembalikan hash hasil agar keluaran antarvarian bisa dibandingkan."""
    g = grayscale(buat_gambar(i, seed, sisi))
    g = operasi_tambahan(g)
    biner = threshold(g, ambang)
    return hashlib.sha256(bytes(v for baris in biner for v in baris)).hexdigest()
