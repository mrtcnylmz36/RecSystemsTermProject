from typing import Optional

from weights import (
    KriterAgirliklari,
    agirlik_normalize_et,
    ON_SIRALAMA_KRITERLERI
)

from semantik_puanlama import SemantikPuanlar


def genel_wsm_puanla(
    on_siralama_puani: Optional[float],
    semantik_puanlar: SemantikPuanlar,
    agirliklar: KriterAgirliklari
) -> tuple[Optional[float], float]:

    normalize_agirliklar = agirlik_normalize_et(agirliklar)

    if not normalize_agirliklar:
        raise ValueError("En az bir kriter puanlanmalıdır.")

    toplam_puan = 0.0
    kapsama = 0.0

    # Sayısal kriterlerin toplam ağırlığı
    sayisal_agirlik = 0.0

    for kriter, agirlik in normalize_agirliklar.items():

        if kriter in ON_SIRALAMA_KRITERLERI:

            sayisal_agirlik += agirlik

    # Sayısal ön sıralama puanı
    if on_siralama_puani is not None:

        toplam_puan += on_siralama_puani * sayisal_agirlik

        kapsama += sayisal_agirlik

    # Semantik kriterlerin puanlanması
    for kriter in SemantikPuanlar.model_fields:

        if kriter not in normalize_agirliklar:
            continue

        kriter_puani = getattr(semantik_puanlar, kriter)

        if kriter_puani is None:
            continue

        normalize_puan = (kriter_puani.puan - 1) / 4

        agirlik = normalize_agirliklar[kriter]

        toplam_puan += normalize_puan * agirlik

        kapsama += agirlik

    # son puanın hesaplanması
    if kapsama == 0:
        return None, 0.0

    son_puan = toplam_puan / kapsama

    return son_puan, kapsama
