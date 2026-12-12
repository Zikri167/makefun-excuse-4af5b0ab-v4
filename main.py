# Penjual keliling itu datang membawa barang dagangan paling sunyi sedunia:
# keheningan, dikemas rapi, ditawarkan dari pintu ke pintu tanpa suara.
# Program kecil ini mengabadikan sebelas menit penolakan yang gagal total itu.

from pathlib import Path


def rakit_alasan_penjual_senyap() -> str:
    # Potongan pertama: si salesman dan dagangan bisunya tiba di ambang pintu.
    kedatangan_pedagang_keheningan = "A door-to-door salesman was selling silence, "
    # Potongan kedua: kata "tidak" ternyata butuh sebelas menit untuk mendarat.
    penolakan_sebelas_menit = "and saying no took eleven minutes "
    # Potongan terakhir: setiap demonstrasi justru membuktikan produknya gagal.
    demonstrasi_yang_membantah_diri = "because he kept demonstrating the product."
    # Tiga potongan disatukan seperti percakapan yang tak kunjung mau selesai.
    return (
        kedatangan_pedagang_keheningan
        + penolakan_sebelas_menit
        + demonstrasi_yang_membantah_diri
    )


def periksa_keheningan_satu_baris(alasan_penjual_senyap: str) -> str:
    # Penjaga gerbang: alasan harus tetap satu baris, seperti janji si salesman.
    if "\n" in alasan_penjual_senyap or "\r" in alasan_penjual_senyap:
        raise ValueError("alasan bocor jadi dua baris, keheningan gagal total")
    # Panjangnya dijaga di rentang wajar; sebelas menit sudah cukup lama.
    if not 1 <= len(alasan_penjual_senyap) <= 200:
        raise ValueError("alasan kepanjangan, demonstrasinya tidak berhenti-berhenti")
    # Lolos pemeriksaan, alasan boleh lewat pintu tanpa mengetuk lagi.
    return alasan_penjual_senyap


def titipkan_alasan_ke_berkas() -> None:
    # Folder tujuan disiapkan dulu, seandainya belum ada yang membukakan pintu.
    folder_tujuan_entry = Path("/output")
    folder_tujuan_entry.mkdir(parents=True, exist_ok=True)
    # Alasan dirakit lalu diperiksa; yang menulis tetap tangan yang sama.
    alasan_siap_titip = periksa_keheningan_satu_baris(rakit_alasan_penjual_senyap())
    # Satu baris alasan, satu newline penutup — tidak lebih, demi keheningan.
    berkas_alasan_terlambat = folder_tujuan_entry / "entry.txt"
    berkas_alasan_terlambat.write_text(alasan_siap_titip + "\n", encoding="utf-8")


# Pintu diketuk sekali saja di sini; sisanya biar demonstrasi yang bicara.
if __name__ == "__main__":
    titipkan_alasan_ke_berkas()
