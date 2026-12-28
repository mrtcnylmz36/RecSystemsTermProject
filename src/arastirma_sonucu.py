from pydantic import BaseModel, Field


class Kanit(BaseModel):
    kaynak_url: str
    metin: str


class ArastirmaBulgusu(BaseModel):
    iddia: str
    kanitlar: list[Kanit] = Field(min_length=1)


class AracArastirmaSonucu(BaseModel):
    arac: str

    kullanici_deneyimleri: list[ArastirmaBulgusu] = Field(default_factory=list)
    uzman_degerlendirmeleri: list[ArastirmaBulgusu] = Field(default_factory=list)
    guvenilirlik: list[ArastirmaBulgusu] = Field(default_factory=list)
    konfor: list[ArastirmaBulgusu] = Field(default_factory=list)
    bakim_maliyeti: list[ArastirmaBulgusu] = Field(default_factory=list)
    kronik_sorunlar: list[ArastirmaBulgusu] = Field(default_factory=list)
    ikinci_el_satis_kolayligi: list[ArastirmaBulgusu] = Field(default_factory=list)
    kullanici_memnuniyeti: list[ArastirmaBulgusu] = Field(default_factory=list)
    gercek_yakit_tuketimi: list[ArastirmaBulgusu] = Field(default_factory=list)
    
