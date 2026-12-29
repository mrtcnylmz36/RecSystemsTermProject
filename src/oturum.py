from uuid import uuid4
from dataclasses import dataclass
from typing import Optional

import pandas as pd


@dataclass
class SohbetOturumu:

    mesajlar: list
    ilanlar: pd.DataFrame


oturumlar: dict[str, SohbetOturumu] = {}


def oturum_olustur(
    mesajlar: list,
    ilanlar: pd.DataFrame
) -> str:

    oturum_id = str(uuid4())

    oturumlar[oturum_id] = SohbetOturumu(
        mesajlar=mesajlar,
        ilanlar=ilanlar
    )

    return oturum_id


def oturum_getir(oturum_id: str) -> Optional[SohbetOturumu]:

    return oturumlar.get(oturum_id)