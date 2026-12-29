export async function tercihCikar(mesaj, oncekiTercih = null) {
  const response = await fetch("/api/tercih", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      mesaj,
      onceki_tercih: oncekiTercih,
    }),
  });

  if (!response.ok) {
    throw new Error("Tercihler alınamadı.");
  }

  return response.json();
}

export async function kriterleriGetir() {
  const response = await fetch("/api/kriterler");

  if (!response.ok) {
    throw new Error("Kriterler alınamadı.");
  }

  return response.json();
}

export async function oneriAl(tercih, agirliklar, mesaj) {
  const response = await fetch("/api/oneri", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ mesaj, tercih, agirliklar }),
  });

  if (!response.ok) {
    throw new Error("Araç önerileri alınamadı.");
  }

  return response.json();
}

export async function sohbetGonder(oturumId, mesaj, ilanId = null) {
  const response = await fetch("/api/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      oturum_id: oturumId,
      mesaj: mesaj,
      ilan_id: ilanId,
    }),
  });

  if (!response.ok) {
    throw new Error("Sohbet yanıtı alınamadı.");
  }

  return response.json();
}
