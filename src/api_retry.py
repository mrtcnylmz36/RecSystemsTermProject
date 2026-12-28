import time
import random


def gecici_api_hatasi(hata: Exception) -> bool:

    durum_kodu = getattr(hata, "status_code", None)

    if durum_kodu in (429, 503):
        return True

    hata_metni = str(hata).upper()

    if "RESOURCE_EXHAUSTED" in hata_metni:
        return True

    if "UNAVAILABLE" in hata_metni:
        return True

    return False


def api_tekrar_dene(
    fonksiyon,
    veri,
    max_retries: int = 2,
    ilk_bekleme: float = 5
):

    for deneme in range(max_retries + 1):

        try:

            return fonksiyon(veri)

        except Exception as hata:

            if not gecici_api_hatasi(hata):
                raise

            if deneme == max_retries:
                raise

            bekleme = ilk_bekleme * (2 ** deneme)

            bekleme += random.uniform(0, 1)

            print(f"API hatası: {hata}")
            print(f"{bekleme:.2f} saniye sonra tekrar deneniyor.")

            time.sleep(bekleme)
            

