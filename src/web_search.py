# from ddgs import DDGS

from langchain.tools import tool
from dotenv import load_dotenv
from langchain_tavily import TavilySearch

import time
from requests.exceptions import ConnectionError, Timeout

# @tool
# def web_search(query: str) -> list:
#     """Araçlar hakkında internette araştırma yapar."""

#     results = DDGS(timeout=15).text(
#         query,
#         region="tr-tr",
#         max_results=5,
#         backend="auto"
#     )

#     return results




load_dotenv()

search_tool = TavilySearch(
    max_results=5,
    search_depth="basic",
    include_answer=False,
    include_raw_content=False
)

ARAMA_KATEGORILERI = {
    "kullanici_deneyimleri":
        "kullanıcı yorumları kullanıcı memnuniyeti uzun dönem deneyimleri",

    "uzman_degerlendirmeleri":
        "uzman incelemesi sürüş konforu performans gerçek yakıt tüketimi",

    "guvenilirlik":
        "kronik sorunlar arızalar motor şanzıman güvenilirlik",

    "maliyet_ve_piyasa":
        "bakım maliyetleri yedek parça ikinci el satış kolaylığı"
}

@tool
def web_search(arac: str) -> dict:
    """Verilen araç hakkında dört farklı kategoride araştırma yapar."""

    arastirma_sonuclari = {}

    for kategori, konu in ARAMA_KATEGORILERI.items():

        query = f"{arac} {konu}"
        
        response = arama_yap(query)

        arastirma_sonuclari[kategori] = response

    return arastirma_sonuclari


def arama_yap(query: str) -> dict:

    for deneme in range(2):

        try:
            response = search_tool.invoke({"query": query})

        except Exception as error:
            response = {"error": error}

        if isinstance(response, dict):

            error = response.get("error")

            if error is None:
                return response

        else:
            error = response

        print(f"Arama hatası: {error}")

        gecici_hata = (
            isinstance(error, (ConnectionError, Timeout))
            or "10053" in str(error)
        )

        if gecici_hata and deneme == 0:
            print("2 saniye sonra tekrar deneniyor...")
            time.sleep(2)
        else:
            break

    return {
        "error": str(error),
        "results": []
    }
    
