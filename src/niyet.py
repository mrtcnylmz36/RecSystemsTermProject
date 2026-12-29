from typing import Literal
from pydantic import BaseModel
from langchain_core.prompts import ChatPromptTemplate

from llm import llm


class MesajNiyeti(BaseModel):
    niyet: Literal["yeni_oneri", "sohbet"]


prompt = ChatPromptTemplate.from_messages([
    ("system", """
    Kullanıcının mesajının amacını belirle.

    yeni_oneri:
    - Yeni araç önerisi istiyor.
    - Araç arama kriterlerini değiştirmek istiyor.
    - Farklı araç alternatifleri istiyor.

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