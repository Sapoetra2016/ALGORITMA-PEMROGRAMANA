def hitung_ongkir(berat, anggota):
    if type(berat) is not int:
        raise TypeError("Berat harus berupa bilangan bulat.")
    if berat < 1 or berat > 10:
        raise ValueError("Berat paket harus berada pada rentang 1 sampai 10 kg.")
    if type(anggota) is not bool:
        raise TypeError("Status anggota harus berupa True atau False.")

    if berat <= 2:
        ongkir_awal = 10000
    else:
        ongkir_awal = 10000 + ((berat - 2) * 3000)

    if anggota:
        biaya_akhir = ongkir_awal * 0.90
    else:
        biaya_akhir = ongkir_awal

    return int(biaya_akhir)


def main():
    data_paket = [
        (2, True),
        (5, False),
        (0, True),
        (3, True)
    ]

    total_pendapatan = 0
    jumlah_ditolak = 0

    print("=== REKAP ONGKIR KOPERASI ===")

    for nomor, (berat, anggota) in enumerate(data_paket, start=1):
        status = "Anggota" if anggota else "Umum"

        try:
            biaya = hitung_ongkir(berat, anggota)
            total_pendapatan += biaya
            print(
                f"Paket {nomor}: Berat {berat} kg | Status {status} "
                f"| Ongkir Rp{biaya:,.0f}".replace(",", ".")
            )
        except (TypeError, ValueError) as error:
            jumlah_ditolak += 1
            print(
                f"Paket {nomor}: Berat {berat} kg | Status {status} "
                f"| DITOLAK: {error}"
            )

    print("--------------------------------")
    print(f"Total pendapatan : Rp{total_pendapatan:,.0f}".replace(",", "."))
    print(f"Jumlah data ditolak: {jumlah_ditolak}")


if __name__ == "__main__":
    main()
