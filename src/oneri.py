import pandas as pd

from tercih import KullaniciTercihi
from weights import KriterAgirliklari
from filter import arac_filtrele
from on_siralama import wsm_puanla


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