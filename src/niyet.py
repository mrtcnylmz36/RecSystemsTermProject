from typing import Literal
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate

from llm import llm


class MesajNiyeti(BaseModel):
    niyet: Literal["yeni_oneri", "tercih_guncelle", "sohbet"]


prompt = ChatPromptTemplate.from_messages([
    ("system", """
    Kullanıcının mesajının amacını belirle.

    yeni_oneri:
    - Kullanıcı bağımsız, yeni bir araç araması başlatmak istiyor.
    - Önceki tercihlerini kullanmadan yeni bir talep belirtiyor.

    tercih_guncelle:
    - Mevcut araç arama tercihlerini değiştirmek istiyor.
    - Bütçe, yakıt, model yılı veya diğer filtreleri güncelliyor.
    - Önceki tercihlerin devam etmesini istiyor.

    sohbet:
    - Önerilen araçlar hakkında soru soruyor.
    - Araçları karşılaştırmak istiyor.
    - Önerinin nedenini öğrenmek istiyor.

    Sadece mesajın niyetini belirle.
    Soruyu cevaplama ve araç önerme.
    """),
    ("human", "{mesaj}")
])

chain = prompt | llm.with_structured_output(MesajNiyeti)


def niyet_belirle(mesaj: str) -> MesajNiyeti:

    return chain.invoke({"mesaj": mesaj})