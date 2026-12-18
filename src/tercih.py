from typing import Literal, Optional
from pydantic import BaseModel
from llm import llm


class Tercih(BaseModel):
    
    konum: Optional[str] = None
    marka: Optional[str] = None
    seri: Optional[str] = None
    model: Optional[str] = None

    min_fiyat: Optional[float] = None
    max_fiyat: Optional[float] = None

    
    min_yil: Optional[int] = None
    max_yil: Optional[int] = None

    min_kilometre: Optional[int] = None
    max_kilometre: Optional[int] = None

    vites_tipi: Optional[str] = None
    yakit_tipi: Optional[str] = None
    kasa_tipi: Optional[str] = None
    cekis: Optional[str] = None

    min_motor_hacmi: Optional[float] = None
    max_motor_hacmi: Optional[float] = None

    min_motor_gucu: Optional[float] = None
    max_motor_gucu: Optional[float] = None

    max_ortalama_yakit_tuketimi: Optional[float] = None
    min_yakit_deposu: Optional[float] = None


    max_tramer: Optional[float] = None
    max_degisen: Optional[int] = None
    max_boyali: Optional[int] = None
 
class SemantikTercih(BaseModel):

    kullanim_amaci: Optional[str] = None
    dusuk_bakim_maliyeti: Optional[Literal[1, 2, 3, 4, 5]] = None
    yuksek_guvenilirlik: Optional[Literal[1, 2, 3, 4, 5]] = None
    dusuk_yakit_tuketimi: Optional[Literal[1, 2, 3, 4, 5]] = None
    yuksek_konfor: Optional[Literal[1, 2, 3, 4, 5]] = None
    yuksek_performans: Optional[Literal[1, 2, 3, 4, 5]] = None
    az_kronik_sorun: Optional[Literal[1, 2, 3, 4, 5]] = None
    ikinci_el_satis_kolayligi: Optional[Literal[1, 2, 3, 4, 5]] = None
    yuksek_kullanici_memnuniyeti: Optional[Literal[1, 2, 3, 4, 5]] = None
    ek_tercihler: Optional[list[str]] = None
     
    
class KullaniciTercihi(BaseModel):
    yapilandirilmis: Tercih
    semantik:SemantikTercih
