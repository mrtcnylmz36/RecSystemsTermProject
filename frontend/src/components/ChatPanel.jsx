import { useState } from "react";
import {
  tercihCikar,
  kriterleriGetir,
  oneriAl,
  sohbetGonder,
} from "../services/api";
import CriteriaPanel from "./CriteriaPanel";
import ReactMarkdown from "react-markdown";

const HAZIR_SORULAR = [
  "Bu araç neden önerildi?",
  "Kronik sorunları nelerdir?",
  "Yakıt tüketimi nasıl?",
  "Diğer araçlarla karşılaştır.",
];

const ORNEK_TALEPLER = [
  "1 milyon TL bütçem var. Otomatik ve ekonomik bir araç arıyorum.",
  "750 bin TL bütçeyle düşük kilometreli bir araç istiyorum.",
  "1,5 milyon TL bütçeyle otomatik SUV araç öner.",
];

function ChatPanel({ setAraclar, seciliArac }) {
  const [aracTalebi, setAracTalebi] = useState("");
  const [oturumId, setOturumId] = useState(null);
  const [yuklenmeDurumu, setYuklenmeDurumu] = useState(null);
  const yukleniyor = yuklenmeDurumu !== null;
  const [kriterler, setKriterler] = useState(null);
  const [kriterPaneliAcik, setKriterPaneliAcik] = useState(false);
  const [puanlar, setPuanlar] = useState({});
  const [mesaj, setMesaj] = useState("");
  const [tercih, setTercih] = useState(null);

  const [mesajlar, setMesajlar] = useState([
    {
      role: "assistant",
      content: "Merhaba! Nasıl bir araç arıyorsunuz?",
    },
  ]);

  async function mesajGonder(metin = mesaj) {
    if (!metin.trim() || yukleniyor) return;

    setYuklenmeDurumu("Asistan düşünüyor...");

    setMesajlar((previous) => [...previous, { role: "user", content: metin }]);

    setMesaj("");

    let tercihGuncelleniyor = false;

    try {
      if (oturumId) {
        const sonuc = await sohbetGonder(
          oturumId,
          metin,
          seciliArac?.ilan_id ?? null,
        );

        if (sonuc.niyet === "sohbet") {
          setMesajlar((previous) => [
            ...previous,
            {
              role: "assistant",
              content: sonuc.cevap,
            },
          ]);

          return;
        }

        tercihGuncelleniyor = sonuc.niyet === "tercih_guncelle";
      }

      const sonuc = await tercihCikar(
        metin,
        tercihGuncelleniyor ? tercih : null,
      );

      setTercih(sonuc);
      setAracTalebi(metin);

      const kriterListesi = await kriterleriGetir();

      setKriterler(kriterListesi);
      setPuanlar({});
      setKriterPaneliAcik(true);
      setOturumId(null);
      setAraclar([]);

      const ozet = Object.entries({
        ...sonuc.yapilandirilmis,
        ...sonuc.semantik,
      })
        .filter(([, deger]) => deger != null)
        .map(([alan, deger]) =>
          deger === true
            ? alan.replaceAll("_", " ")
            : `${alan.replaceAll("_", " ")}: ${deger}`,
        )
        .join("\n");

      setMesajlar((previous) => [
        ...previous,
        {
          role: "assistant",
          content: ozet
            ? `Belirlediğim araç tercihleri:\n${ozet}`
            : "Belirli bir zorunlu filtre belirtmediniz.",
        },
      ]);
    } catch (hata) {
      setMesajlar((previous) => [
        ...previous,
        {
          role: "assistant",
          content: "Bir hata oluştu. Lütfen tekrar deneyiniz.",
        },
      ]);
    } finally {
      setYuklenmeDurumu(null);
    }
  }

  async function araclariGetir() {
    if (!tercih || yukleniyor) return;

    setYuklenmeDurumu("Araçlar araştırılıyor...");

    try {
      const sonuc = await oneriAl(tercih, puanlar, aracTalebi);

      setOturumId(sonuc.oturum_id);
      setAraclar(sonuc.ilanlar);
      setKriterPaneliAcik(false);

      setMesajlar((previous) => [
        ...previous,
        {
          role: "assistant",
          content: sonuc.ilanlar.length
            ? `Tercihlerinize uygun ${sonuc.ilanlar.length} araç buldum.`
            : "Tercihlerinize uygun araç bulunamadı.",
        },
      ]);
    } catch {
      setMesajlar((previous) => [
        ...previous,
        {
          role: "assistant",
          content: "Araç önerileri alınamadı.",
        },
      ]);
    } finally {
      setYuklenmeDurumu(null);
    }
  }
  return (
    <div className="mt-4 flex flex-1 flex-col gap-4 lg:min-h-0">
      <div className="flex-1 space-y-4 lg:min-h-0 lg:overflow-y-auto pr-1">
        {mesajlar.map((item, index) => (
          <div
            key={index}
            className={
              item.role === "user"
                ? "chat chat-end w-full"
                : "chat chat-start w-full"
            }
          >
            <div
              className={
                item.role === "user"
                  ? "chat-bubble bg-teal-100 text-slate-800 whitespace-pre-line"
                  : "chat-bubble bg-slate-100 text-slate-800 whitespace-pre-line"
              }
            >
              {item.role === "assistant" ? (
                <div className="space-y-2 [&_ul]:list-disc [&_ol]:list-decimal [&_li]:ml-5 [&_a]:underline [&_a]:text-teal-700 [&_h2]:font-bold [&_h3]:font-bold">
                  <ReactMarkdown>{item.content}</ReactMarkdown>
                </div>
              ) : (
                item.content
              )}
            </div>
          </div>
        ))}

        {mesajlar.length === 1 && (
          <div className="flex flex-col gap-2">
            <p className="text-sm text-slate-500">Örnek araç talepleri</p>

            {ORNEK_TALEPLER.map((talep) => (
              <button
                key={talep}
                className="btn btn-outline h-auto py-3 justify-start text-left whitespace-normal"
                onClick={() => mesajGonder(talep)}
                disabled={yukleniyor}
              >
                {talep}
              </button>
            ))}
          </div>
        )}

        {kriterler && kriterPaneliAcik && (
          <div className="space-y-3">
            <CriteriaPanel
              kriterler={kriterler}
              puanlar={puanlar}
              setPuanlar={setPuanlar}
            />

            <button
              className="btn bg-teal-700 text-white w-full"
              onClick={araclariGetir}
              disabled={yukleniyor}
            >
              {yukleniyor ? "Araştırılıyor..." : "Araçları öner"}
            </button>
          </div>
        )}

        {yukleniyor && (
          <div className="chat chat-start" role="status">
            <div className="chat-bubble bg-slate-100 text-slate-600 flex items-center gap-3">
              <span className="loading loading-dots loading-sm text-teal-700"></span>
              <span>{yuklenmeDurumu}</span>
            </div>
          </div>
        )}
      </div>
      {tercih && kriterler && !kriterPaneliAcik && (
        <button
          type="button"
          className="btn btn-sm btn-outline self-start"
          onClick={() => setKriterPaneliAcik(true)}
          disabled={yukleniyor}
        >
          Kriterleri düzenle
        </button>
      )}
      {seciliArac && (
        <div className="rounded-xl bg-teal-50 border border-teal-200 p-3">
          <p className="text-xs text-teal-700">Seçili araç</p>

          <p className="font-semibold">
            {seciliArac.marka} {seciliArac.seri} {seciliArac.yil}
          </p>

          <p className="text-sm text-slate-500">{seciliArac.model}</p>
        </div>
      )}
      {oturumId && seciliArac && (
        <div className="flex flex-wrap gap-2">
          {HAZIR_SORULAR.map((soru) => (
            <button
              key={soru}
              type="button"
              className="btn btn-sm btn-outline"
              onClick={() => mesajGonder(soru)}
              disabled={yukleniyor}
            >
              {soru}
            </button>
          ))}
        </div>
      )}
      <div className="mt-auto flex items-end gap-2 shrink-0">
        <textarea
          className="textarea w-full"
          placeholder="Araç talebinizi yazın..."
          value={mesaj}
          onChange={(event) => setMesaj(event.target.value)}
          onKeyDown={(event) => {
            if (event.key === "Enter" && !event.shiftKey) {
              event.preventDefault();
              mesajGonder();
            }
          }}
        />

        <button
          className="btn btn-primary"
          onClick={() => mesajGonder()}
          disabled={!mesaj.trim() || yukleniyor}
        >
          {yukleniyor ? "Bekleyin..." : "Gönder"}
        </button>
      </div>
    </div>
  );
}

export default ChatPanel;
