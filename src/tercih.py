from typing import Literal, Optional
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate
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

    vites_tipi: Optional[Literal[
        "Otomatik", "Düz", "Yarı Otomatik"
    ]] = None

    yakit_tipi: Optional[Literal[
        "Benzin", "Hibrit", "LPG & Benzin", "Dizel", "Elektrik"
    ]] = None

    kasa_tipi: Optional[Literal[
        "Sedan", "Hatchback", "Hatchback/3", "Hatchback/5",
        "Station wagon", "MPV", "Coupe", "Cabrio",
        "SUV", "Roadster", "Pick-up"
    ]] = None

    cekis: Optional[Literal[
        "Önden Çekiş", "Arkadan İtiş",
        "4WD (Sürekli)", "AWD (Elektronik)", "4x4"
    ]] = None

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


structured_llm = llm.with_structured_output(
    KullaniciTercihi
)

KATEGORI_KURALLARI = """
Kategori eşleştirme kuralları:

- Manuel vites için "Düz" kullan.
- LPG'li araç için "LPG & Benzin" kullan.
- Elektrikli araç için "Elektrik" kullan.
- Hybrid için "Hibrit" kullan.
- Kapı sayısı belirtilmemiş hatchback için "Hatchback" kullan.
- 3 kapılı hatchback için "Hatchback/3" kullan.
- 5 kapılı hatchback için "Hatchback/5" kullan.
- Genel dört çeker talebi için "4x4" kullan.
- AWD için "AWD (Elektronik)" kullan.
- 4WD için "4WD (Sürekli)" kullan.
- Arkadan çekiş için "Arkadan İtiş" kullan.
- Mercedes-Benz için "Mercedes - Benz" kullan.
- Škoda için "Skoda", Citroën için "Citroen" kullan.
- Volkswagen için VW kısaltmasını marka değeri olarak kullanma.
- Civic, Corolla, Clio gibi model ailelerini seri alanına yaz.
- Motor ve donanım varyantını yalnızca belirtilmişse model alanına yaz.
- Belirtilmeyen kategorileri None olarak bırak.
- "-" değerini kategori olarak üretme.
"""

prompt = ChatPromptTemplate.from_messages([

    ("system", """
    Sen ikinci el araç öneri sisteminin
    kullanıcı tercih analiz bileşenisin.

    Kullanıcı mesajından yapılandırılmış ve
    semantik araç tercihlerini çıkar.

    Kurallar:

    - Belirtilmeyen tercihleri None olarak bırak.
    - Kullanıcı adına tercih uydurma.
    - Fiyat ve tramer değerleri TL cinsinden olmalıdır.
    - Motor hacmi cc cinsinden olmalıdır.
    - Motor gücü beygir cinsinden olmalıdır.
    - Yakıt tüketimi litre/100 km cinsinden olmalıdır.
    - Değişensiz araç için max_degisen = 0 kullan.
    - Boyasız araç için max_boyali = 0 kullan.
    - Hasar kayıtsız araç için max_tramer = 0 kullan.
    - Belirsiz ifadelerden kesin sayısal sınırlar üretme.
    - Esnek tercihleri zorunlu filtrelere dönüştürme.

    Semantik tercihlerin önem dereceleri:

    1: Çok az önemli
    2: Az önemli
    3: Orta derecede önemli
    4: Çok önemli
    5: Son derece önemli

    - Semantik kriterlerin önem derecelerini yalnızca kullanıcı
    açıkça 1-5 arasında puan belirtmişse çıkar.
    - Kullanıcı adına önem derecesi tahmin etme.
    - Kullanıcı puan belirtmemişse ilgili alanı None olarak bırak.
    - Puan belirtilmeyen semantik tercihleri ek_tercihler alanında sakla.
    - Kullanıcının belirttiği diğer tercihleri ek_tercihler alanında sakla.

    Araç önerme.
    İnternet araştırması yapma.
    Sadece kullanıcı tercihlerini çıkar.
    """ + KATEGORI_KURALLARI),

    ("human", "{mesaj}")
])

chain = prompt | structured_llm

def tercih_cikar(mesaj: str) -> KullaniciTercihi:

    return chain.invoke({"mesaj": mesaj})

