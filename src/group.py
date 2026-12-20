import pandas as pd



def arac_gruplandir(data:pd.DataFrame) -> pd.DataFrame:
    
    GRUP_SUTUNLARI = [
    "marka",
    "seri",
    "model",
    #"yil",
    #"vites_tipi",
    ]
    
    gruplar = data.groupby(
            GRUP_SUTUNLARI,
            dropna=False,
            sort=False,
            observed=True
        ).agg(
            ilan_sayisi=("fiyat", "size"),
            ilan_indeksleri=("fiyat", lambda x: x.index.tolist())
            ).reset_index()
        
    return gruplar
