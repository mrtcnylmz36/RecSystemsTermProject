from typing import Literal, Optional
from pydantic import BaseModel


Puan = Literal[1, 2, 3, 4, 5]


class KriterPuani(BaseModel):

    puan: Puan
    gerekce: str


class SemantikPuanlar(BaseModel):

    yuksek_guvenilirlik: Optional[KriterPuani] = None
    yuksek_konfor: Optional[KriterPuani] = None
    dusuk_bakim_maliyeti: Optional[KriterPuani] = None
    az_kronik_sorun: Optional[KriterPuani] = None
    ikinci_el_satis_kolayligi: Optional[KriterPuani] = None
    yuksek_kullanici_memnuniyeti: Optional[KriterPuani] = None