"""Input dan tampilan untuk tiga mode Split Bill."""

import kalkulasi as kalk


def _input_integer(prompt, minimum=None):
    """Meminta bilangan bulat dengan batas minimum opsional."""
    while True:
        try:
            nilai = int(input(prompt))
            if minimum is not None and nilai < minimum:
                print(f"Nilai minimal adalah {minimum}.")
                continue
            return nilai
        except ValueError:
            print("Input harus berupa angka bulat.")


def equal_mode():
    print("\nMasukkan nama pemesan dipisahkan koma.")
    pemakan = [
        nama.strip()
        for nama in input("Siapa saja yang makan? : ").split(",")
        if nama.strip()
    ]

    if not pemakan:
        print("Minimal harus ada satu pemesan.")
        return {}

    total = _input_integer("Total harga: Rp", minimum=1)
    return kalk.equal(total, pemakan)


def indive_mode():
    para_pemesan = {}

    print("\nMasukkan nama pemesan. Tekan Enter kosong untuk selesai.")
    while True:
        pemesan = input("Siapa pesan? : ").strip()

        if not pemesan:
            if para_pemesan:
                break
            print("Masukkan minimal satu pemesan.")
            continue

        if pemesan in para_pemesan:
            print("Nama pemesan sudah terdaftar.")
            continue

        para_pemesan[pemesan] = {}
        print("Masukkan pesanan. Tekan Enter kosong untuk selesai.")

        while True:
            pesanan = input("- Nama pesanan: ").strip()
            if not pesanan:
                break

            harga = _input_integer("  Harga satuan: Rp", minimum=1)
            kuantitas = _input_integer("  Banyak pesanan [1]: ", minimum=1)
            para_pemesan[pemesan][pesanan] = (harga, kuantitas)

    return para_pemesan


def proporsion_mode():
    total = _input_integer("Berapa total harga? Rp", minimum=1)
    para_pemesan = {}
    pembagian = 0

    print("\nMasukkan nama dan persentase masing-masing pemesan.")
    print("Total persentase harus tepat 100%.")

    while pembagian < 100:
        print(f"Proporsi yang belum dibagikan: {100 - pembagian}%")
        pemesan = input("Siapa yang pesan? : ").strip()

        if not pemesan:
            print("Nama tidak boleh kosong.")
            continue

        if pemesan in para_pemesan:
            print("Pemesan sudah terdaftar.")
            continue

        proporsi = _input_integer("Proporsi pemesan (1-100): ", minimum=1)

        if proporsi > 100:
            print("Proporsi maksimal 100%.")
            continue

        if pembagian + proporsi > 100:
            print(f"Melebihi 100%. Sisa proporsi hanya {100 - pembagian}%.")
            continue

        para_pemesan[pemesan] = proporsi
        pembagian += proporsi

    return kalk.proportional(total, para_pemesan)


def split_mode():
    while True:
        mode = input(
            "\nPilih Mode Split:\n"
            "A. Equal Split\n"
            "B. Individual Split\n"
            "C. Proporsional Split\n"
            "Q. Keluar\n"
            "| "
        ).strip().upper()

        if mode == "Q":
            print("Program selesai.")
            return

        if mode == "A":
            print("\nPembayaran Equal:")
            hasil = equal_mode()
            for nama, bayar in hasil.items():
                print(f"{nama}: Rp{bayar:,}".replace(",", "."))

        elif mode == "B":
            print("\nPembayaran Individual:")
            pesanan = indive_mode()
            hasil = kalk.individual(pesanan)

            for nama, daftar in pesanan.items():
                print(f"\nNama: {nama}")
                for item, (harga, kuantitas) in daftar.items():
                    subtotal = harga * kuantitas
                    print(
                        f"- {item}: {kuantitas} x Rp{harga:,} "
                        f"= Rp{subtotal:,}".replace(",", ".")
                    )
                print(
                    f"Total {nama}: Rp{hasil[nama]:,}".replace(",", ".")
                )

        elif mode == "C":
            print("\nPembayaran Proporsional:")
            hasil = proporsion_mode()
            for nama, bayar in hasil.items():
                print(f"{nama}: Rp{bayar:,}".replace(",", "."))

        else:
            print("Pilihan tidak valid. Pilih A, B, C, atau Q.")
