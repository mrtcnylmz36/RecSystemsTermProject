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
    
    
tercih = Tercih(
    max_fiyat=900000,
    vites_tipi="Otomatik",
    yakit_tipi="Dizel",
    min_yil=2015,
    max_degisen=0,
    max_boyali=2,
    max_tramer=0
)

print(tercih.model_dump(exclude_none=True))