import pandas as pd
from tercih import Tercih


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

            maske &= (
                data[alan].astype("string")
                .str.strip()
                .str.casefold()
                .eq(deger.strip().casefold())
                .fillna(False)
            )

    return data.loc[maske.fillna(False)]


