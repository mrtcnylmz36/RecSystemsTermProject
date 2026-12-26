from typing import Literal, Optional
from pydantic import BaseModel

OnemDerecesi = Literal[1,2,3,4,5]

class KriterAgirliklari(BaseModel):
    dusuk_fiyat: Optional[OnemDerecesi] = None
    dusuk_kilometre: Optional[OnemDerecesi] = None
    yeni_model: Optional[OnemDerecesi] = None
    dusuk_yakit_tuketimi: Optional[OnemDerecesi] = None
    dusuk_tramer: Optional[OnemDerecesi] = None
    az_degisen: Optional[OnemDerecesi] = None
    az_boyali: Optional[OnemDerecesi] = None
    yuksek_performans: Optional[OnemDerecesi] = None

    yuksek_guvenilirlik: Optional[OnemDerecesi] = None
    yuksek_konfor: Optional[OnemDerecesi] = None
    dusuk_bakim_maliyeti: Optional[OnemDerecesi] = None
    az_kronik_sorun: Optional[OnemDerecesi] = None
    ikinci_el_satis_kolayligi: Optional[OnemDerecesi] = None
    yuksek_kullanici_memnuniyeti: Optional[OnemDerecesi] = None

