import pandas as pd
from tercih import Tercih

KATEGORI_ESLESMELERI = {
    "vites_tipi": {
        "manuel": ["Düz"],
        "manuel vites": ["Düz"],
        "düz vites": ["Düz"],
        "otomatik vites": ["Otomatik"]
    },
    "yakit_tipi": {
        "lpg": ["LPG & Benzin"],
        "benzinli": ["Benzin"],
        "elektrikli": ["Elektrik"],
        "hybrid": ["Hibrit"]
    },
    "kasa_tipi": {
        "hatchback": ["Hatchback/3", "Hatchback/5"],
        "pikap": ["Pick-up"],
        "station wagon": ["Station wagon"]
    },
    "cekis": {
        "4x4": ["4WD (Sürekli)", "AWD (Elektronik)"],
        "dört çeker": ["4WD (Sürekli)", "AWD (Elektronik)"],
        "arkadan çekiş": ["Arkadan İtiş"],
        "awd": ["AWD (Elektronik)"],
        "4wd": ["4WD (Sürekli)"]
    },
    "marka": {
        "mercedes-benz": ["Mercedes - Benz"],
        "mercedes": ["Mercedes - Benz"],
        "škoda": ["Skoda"],
        "citroën": ["Citroen"],
        "vw": ["Volkswagen"]
    }
}

def arac_filtrele(
    data:pd.DataFrame,
    tercih:Tercih
) -> pd.DataFrame:
    
    maske = pd.Series(True, index=data.index)

    tercihler = tercih.model_dump(exclude_none=True)

    for alan, deger in tercihler.items():

        if alan.startswith("min_"):

            sutun = alan.removeprefix("min_")

            maske &= data[sutun] >= deger

        elif alan.startswith("max_"):

            sutun = alan.removeprefix("max_")

            maske &= data[sutun] <= deger

        elif alan == "konum":

            maske &= data[alan].astype("string").str.contains(
                deger,
                case=False,
                na=False,
                regex=False
            )

        else:

            uygun_degerler = KATEGORI_ESLESMELERI.get(alan, {}).get(
                deger.strip().casefold(),
                [deger]
            )

            uygun_degerler = [
                x.strip().casefold()
                for x in uygun_degerler
            ]

            maske &= (
                data[alan].astype("string")
                .str.strip()
                .str.casefold()
                .isin(uygun_degerler)
            )

    return data.loc[maske.fillna(False)]


