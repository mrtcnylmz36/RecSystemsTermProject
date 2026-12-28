import pandas as pd

from concurrent.futures import ThreadPoolExecutor, as_completed
from research_agent import arac_arastir
from semantik_puanlama import semantik_puanla, SemantikPuanlar
from api_retry import api_tekrar_dene

def grup_arastir(grup: pd.Series):

    arac_bilgileri = []

    for sutun, deger in grup.items():

        if sutun in ["ilan_sayisi", "ilan_indeksleri"]:
            continue

        if pd.isna(deger):
            continue

        arac_bilgileri.append(str(deger))

    arac = " ".join(arac_bilgileri)

    arastirma = None

    try:

        arastirma = arac_arastir(arac)

        semantik_puanlar = api_tekrar_dene(
        semantik_puanla,
        arastirma
    )

    except Exception as hata:

        print(f"{arac} araştırma veya puanlama hatası: {hata}")

        semantik_puanlar = SemantikPuanlar()

    return arac, arastirma, semantik_puanlar


def gruplari_paralel_arastir(
    gruplar: pd.DataFrame,
    max_workers: int = 3
) -> dict:

    sonuclar = {}

    with ThreadPoolExecutor(max_workers=max_workers) as executor:

        gorevler = {}

        for grup_indeksi in gruplar.index:

            grup = gruplar.loc[grup_indeksi]

            gorev = executor.submit(
                grup_arastir,
                grup
            )

            gorevler[gorev] = grup_indeksi

        for gorev in as_completed(gorevler):

            grup_indeksi = gorevler[gorev]

            arac, arastirma, semantik_puanlar = gorev.result()

            sonuclar[grup_indeksi] = (
                arac,
                arastirma,
                semantik_puanlar
            )

            print("\nAraştırması tamamlanan araç:", arac)

    return sonuclar