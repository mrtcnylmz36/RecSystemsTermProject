import pandas as pd
from typing import Literal
from weights import KriterAgirliklari, agirlik_normalize_et
from sklearn.preprocessing import MinMaxScaler


KRITER_ESLESMELERI = {
    "dusuk_fiyat": ("fiyat", "min"),
    "dusuk_kilometre": ("kilometre", "min"),
    "yeni_model": ("yil", "max"),
    "dusuk_yakit_tuketimi": ("ortalama_yakit_tuketimi", "min"),
    "dusuk_tramer": ("tramer", "min"),
    "az_degisen": ("degisen", "min"),
    "az_boyali": ("boyali", "min"),
    "yuksek_performans": ("motor_gucu", "max")
}

def min_max_normalize(
    sutun: pd.Series,
    yon: Literal["min", "max"]
) -> pd.Series:

    scaler = MinMaxScaler()

    normalize = scaler.fit_transform(sutun.to_frame())

    sonuc = pd.Series(
        normalize.ravel(),
        index=sutun.index
    )

    if yon == "min":
        sonuc = 1 - sonuc

    return sonuc

