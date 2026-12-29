from fastapi import FastAPI
from pydantic import BaseModel
from tercih import tercih_cikar, KullaniciTercihi


class TercihIstegi(BaseModel):
    mesaj: str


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