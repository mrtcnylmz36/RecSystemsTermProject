export async function tercihCikar(mesaj) {
  const response = await fetch("/api/tercih", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ mesaj }),
  });

  if (!response.ok) {
    throw new Error("Tercihler alınmadı.");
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

export async function oneriAl(tercih, agirliklar) {
  const response = await fetch("/api/oneri", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ tercih, agirliklar }),
  });

  if (!response.ok) {
    throw new Error("Araç önerileri alınamadı.");
  }

  return response.json();
}
