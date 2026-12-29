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
