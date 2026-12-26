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


KRITERLER = {
    "dusuk_fiyat": "Düşük fiyat",
    "dusuk_kilometre": "Düşük kilometre",
    "yeni_model": "Yeni model yılı",
    "dusuk_yakit_tuketimi": "Düşük yakıt tüketimi",
    "dusuk_tramer": "Düşük hasar kaydı",
    "az_degisen": "Az değişen parça",
    "az_boyali": "Az boyalı parça",
    "yuksek_performans": "Yüksek performans",
    "yuksek_guvenilirlik": "Yüksek güvenilirlik",
    "yuksek_konfor": "Yüksek konfor",
    "dusuk_bakim_maliyeti": "Düşük bakım maliyeti",
    "az_kronik_sorun": "Az kronik sorun",
    "ikinci_el_satis_kolayligi": "İkinci el satış kolaylığı",
    "yuksek_kullanici_memnuniyeti": "Yüksek kullanıcı memnuniyeti"
}

def kriter_puanlarini_al() -> KriterAgirliklari:

    puanlar = {}

    print("Kriterlerin önem derecelerini belirtiniz. 1-5")
    print("Belirtmek istemediğiniz kriteri boş bırakınız.")

    for alan, kriter in KRITERLER.items():

        while True:

            cevap = input(f"{kriter} (1-5): ").strip()

            if cevap == "":
                puanlar[alan] = None
                break

            if cevap in ("1", "2", "3", "4", "5"):
                puanlar[alan] = int(cevap)
                break

            print("Lütfen 1 ile 5 arasında bir puan giriniz.")
    
    return KriterAgirliklari(**puanlar)

