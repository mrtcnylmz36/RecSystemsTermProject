from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from tercih import tercih_cikar, KullaniciTercihi
from weights import KRITERLER, KriterAgirliklari

import json
import pandas as pd
from pathlib import Path
from oneri import araclari_oner


data = pd.read_csv(
    Path(__file__).resolve().parents[1] / "data" / "raw_data.csv"
)

class TercihIstegi(BaseModel):
    mesaj: str

class OneriIstegi(BaseModel):
    tercih: KullaniciTercihi
    agirliklar: KriterAgirliklari
    
    

app = FastAPI(
    title="CarRecSys API"
)


@app.get("/api/health")
def health():

    return {
        "status": "ok",
        "message": "CarRecSys API çalışıyor."
    }
    

@app.post("/api/tercih", response_model = KullaniciTercihi, response_model_exclude_none= True)
def tercih_al(istek: TercihIstegi):
    tercih = tercih_cikar(istek.mesaj)
    return tercih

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

    return json.loads(
        adaylar.to_json(orient="records", force_ascii=False)
    )