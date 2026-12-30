from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from tercih import tercih_cikar, KullaniciTercihi
from weights import KRITERLER, KriterAgirliklari

import json
import pandas as pd
from pathlib import Path
from oneri import araclari_oner

from chat import sohbet_baglami_olustur, sohbet_cevapla
from oturum import oturum_olustur, oturum_getir
from niyet import niyet_belirle

from tercih_guncelle import tercih_guncelle
from fastapi.staticfiles import StaticFiles


data = pd.read_csv(
    Path(__file__).resolve().parents[1] / "data" / "clean_data.csv"
)

class TercihIstegi(BaseModel):
    mesaj: str
    onceki_tercih: KullaniciTercihi | None = None

class OneriIstegi(BaseModel):
    mesaj: str = ""
    tercih: KullaniciTercihi
    agirliklar: KriterAgirliklari
    
class ChatIstegi(BaseModel):
    oturum_id: str
    mesaj: str
    ilan_id: int | None = None
    

app = FastAPI(
    title="CarRecSys API"
)


@app.get("/api/health")
def health():

    return {
        "status": "ok",
        "message": "CarRecSys API çalışıyor."
    }
    

@app.post(
    "/api/tercih",
    response_model=KullaniciTercihi,
    response_model_exclude_none=True
)
def tercih_al(istek: TercihIstegi):

    if istek.onceki_tercih is not None:
        return tercih_guncelle(
            istek.onceki_tercih,
            istek.mesaj
        )

    return tercih_cikar(istek.mesaj)

@app.get("/api/kriterler")
def kriterleri_getir():
    return KRITERLER

@app.post("/api/oneri")
def oneri_al(istek: OneriIstegi):

    try:
        adaylar, arastirma_sonuclari = araclari_oner(
            data,
            istek.tercih,
            istek.agirliklar
        )

    except ValueError as hata:
        raise HTTPException(status_code=400, detail=str(hata))

    if adaylar.empty:
        return {"oturum_id": None, "ilanlar": []}

    mesajlar = sohbet_baglami_olustur(
        istek.mesaj,
        istek.tercih,
        istek.agirliklar,
        adaylar,
        arastirma_sonuclari
    )

    oturum_id = oturum_olustur(mesajlar, adaylar)

    ilanlar = adaylar.rename_axis("ilan_id").reset_index()

    return {
        "oturum_id": oturum_id,
        "ilanlar": json.loads(
            ilanlar.to_json(orient="records", force_ascii=False)
        )
    }
    

@app.post("/api/chat")
def chat_al(istek: ChatIstegi):

    oturum = oturum_getir(istek.oturum_id)

    if oturum is None:
        raise HTTPException(
            status_code=404,
            detail="Oturum bulunamadı."
        )

    soru = istek.mesaj.strip()

    if not soru:
        raise HTTPException(
            status_code=400,
            detail="Mesaj boş olamaz."
        )
    
    niyet = niyet_belirle(soru)

    if niyet.niyet in ["yeni_oneri", "tercih_guncelle"]:
        return {"niyet": niyet.niyet}

    if istek.ilan_id is not None:

        if istek.ilan_id not in oturum.ilanlar.index:
            raise HTTPException(
                status_code=404,
                detail="Araç bulunamadı."
            )

        ilan = oturum.ilanlar.loc[istek.ilan_id]

        soru = f"""
        Seçili araç:
        {ilan.to_json(force_ascii=False)}

        Kullanıcının sorusu:
        {soru}
        """

    cevap, mesajlar = sohbet_cevapla(
        oturum.mesajlar,
        soru
    )

    oturum.mesajlar = mesajlar

    return {
    "niyet": "sohbet",
    "cevap": cevap
    }

frontend_path = Path(__file__).resolve().parents[1] / "frontend" / "dist"

if frontend_path.is_dir():
    app.mount("/", StaticFiles(directory=frontend_path, html=True), name="frontend")