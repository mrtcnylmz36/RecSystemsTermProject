from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate

from tercih import Tercih, SemantikTercih, KullaniciTercihi
from llm import llm
from tercih import KATEGORI_KURALLARI


class TercihDegisikligi(BaseModel):

    yapilandirilmis: Tercih
    semantik: SemantikTercih

    kaldirilacak_yapilandirilmis: list[str] = Field(default_factory=list)
    kaldirilacak_semantik: list[str] = Field(default_factory=list)


prompt = ChatPromptTemplate.from_messages([
    ("system", """
    Kullanıcının mevcut araç tercihlerini ve yeni mesajını incele.

    - Yalnızca değiştirilmesi istenen tercihleri çıkar.
    - Değiştirilmeyen tercihleri None olarak bırak.
    - Tamamen kaldırılması istenen tercihlerin alan adlarını
      ilgili kaldirilacak listesine ekle.
    - Kullanıcı adına yeni tercihler uydurma.
    - Fiyat ve tramer değerlerini TL cinsinden belirt.
    - Motor hacmini cc, yakıt tüketimini litre/100 km olarak belirt.
    - Belirsiz ifadelerden kesin sayısal sınırlar çıkarma.
    """ + KATEGORI_KURALLARI),

    ("human", """
    Mevcut tercihler:
    {onceki_tercih}

    Kullanıcının yeni mesajı:
    {mesaj}
    """)
])

chain = prompt | llm.with_structured_output(TercihDegisikligi)


def degisiklikleri_cikar(
    onceki_tercih: KullaniciTercihi,
    mesaj: str
) -> TercihDegisikligi:

    return chain.invoke({
        "onceki_tercih": onceki_tercih.model_dump_json(exclude_none=True),
        "mesaj": mesaj
    })
    

def tercih_guncelle(
    onceki_tercih: KullaniciTercihi,
    mesaj: str
) -> KullaniciTercihi:

    degisiklik = degisiklikleri_cikar(onceki_tercih, mesaj)

    yapilandirilmis = onceki_tercih.yapilandirilmis.model_dump(
        exclude_none=True
    )

    semantik = onceki_tercih.semantik.model_dump(
        exclude_none=True
    )

    yapilandirilmis.update(
        degisiklik.yapilandirilmis.model_dump(exclude_none=True)
    )

    semantik.update(
        degisiklik.semantik.model_dump(exclude_none=True)
    )

    for alan in degisiklik.kaldirilacak_yapilandirilmis:
        yapilandirilmis.pop(alan, None)

    for alan in degisiklik.kaldirilacak_semantik:
        semantik.pop(alan, None)

    return KullaniciTercihi(
        yapilandirilmis=Tercih(**yapilandirilmis),
        semantik=SemantikTercih(**semantik)
    )