import pandas as pd

from tercih import KullaniciTercihi
from weights import KriterAgirliklari
from filter import arac_filtrele
from on_siralama import wsm_puanla

from group import arac_gruplandir
from paralel_arastirma import gruplari_paralel_arastir
from re_ranking import genel_wsm_puanla


def adaylari_sec(
    data: pd.DataFrame,
    tercih: KullaniciTercihi,
    agirliklar: KriterAgirliklari,
    top_k: int = 5
) -> pd.DataFrame:

    adaylar = arac_filtrele(data, tercih.yapilandirilmis)

    if adaylar.empty:
        return adaylar

    puanlar = wsm_puanla(adaylar, agirliklar)

    en_iyi_puanlar = puanlar.dropna().nlargest(top_k)

    en_iyi_adaylar = adaylar.loc[en_iyi_puanlar.index].copy()

    en_iyi_adaylar["wsm_puani"] = en_iyi_puanlar

    return en_iyi_adaylar

def araclari_oner(
    data: pd.DataFrame,
    tercih: KullaniciTercihi,
    agirliklar: KriterAgirliklari
) -> tuple[pd.DataFrame, dict]:

    adaylar = adaylari_sec(data, tercih, agirliklar)

    if adaylar.empty:
        return adaylar, {}

    gruplar = arac_gruplandir(adaylar)

    arastirma_sonuclari = gruplari_paralel_arastir(
        gruplar,
        max_workers=5
    )

    for grup_indeksi, grup in gruplar.iterrows():

        arac, arastirma, semantik_puanlar = arastirma_sonuclari[grup_indeksi]

        for indeks in grup["ilan_indeksleri"]:

            genel_puan, kapsama = genel_wsm_puanla(
                adaylar.loc[indeks, "wsm_puani"],
                semantik_puanlar,
                agirliklar
            )

            adaylar.loc[indeks, "genel_wsm_puani"] = genel_puan
            adaylar.loc[indeks, "kapsama"] = kapsama
            adaylar.loc[indeks, "grup_indeksi"] = grup_indeksi

    adaylar = adaylar.sort_values(
        by=["genel_wsm_puani", "kapsama"],
        ascending=[False, False]
    )

    return adaylar.head(3), arastirma_sonuclari