"""Fungsi perhitungan untuk aplikasi Split Bill."""


def equal(total, people):
    """Membagi total secara merata dan membagikan sisa rupiah tanpa hilang."""
    if total < 0:
        raise ValueError("Total tidak boleh negatif.")
    if not people:
        raise ValueError("Daftar pemesan tidak boleh kosong.")

    jumlah_orang = len(people)
    dasar, sisa = divmod(total, jumlah_orang)

    return {
        nama: dasar + (1 if index < sisa else 0)
        for index, nama in enumerate(people)
    }


def individual(items):
    """Menghitung total pembayaran setiap orang dari daftar pesanannya."""
    hasil = {}

    for nama, pesanan in items.items():
        hasil[nama] = sum(
            harga * kuantitas
            for harga, kuantitas in pesanan.values()
        )

    return hasil


def proportional(total, proportions):
    """Menghitung pembayaran proporsional dengan total tepat sama dengan tagihan."""
    if total < 0:
        raise ValueError("Total tidak boleh negatif.")
    if not proportions:
        raise ValueError("Daftar proporsi tidak boleh kosong.")
    if sum(proportions.values()) != 100:
        raise ValueError("Jumlah proporsi harus tepat 100%.")

    # Metode largest remainder agar pembulatan tidak mengubah total tagihan.
    nilai_tepat = {
        nama: total * persen / 100
        for nama, persen in proportions.items()
    }
    hasil = {
        nama: int(nilai)
        for nama, nilai in nilai_tepat.items()
    }

    sisa = total - sum(hasil.values())
    urutan = sorted(
        proportions,
        key=lambda nama: nilai_tepat[nama] - hasil[nama],
        reverse=True
    )

    for nama in urutan[:sisa]:
        hasil[nama] += 1

    return hasil
