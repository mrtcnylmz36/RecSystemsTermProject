import ChatPanel from "./components/ChatPanel";
import { useState } from "react";
import RecommendationPanel from "./components/RecommendationPanel";

function App() {
  const [araclar, setAraclar] = useState([]);
  const [seciliArac, setSeciliArac] = useState(null);

  function araclariGuncelle(yeniAraclar) {
    setAraclar(yeniAraclar);
    setSeciliArac(null);
  }

  return (
    <div className="min-h-screen lg:h-dvh lg:overflow-hidden flex flex-col bg-slate-100">
      <header className="bg-white px-8 py-5">
        <h1 className="text-3xl font-bold text-teal-800">CarRecSys</h1>
      </header>

      <main className="grid grid-cols-1 lg:grid-cols-[44fr_56fr] lg:grid-rows-[minmax(0,1fr)] gap-4 p-4 flex-1 lg:min-h-0">
        <section className="bg-white border border-slate-200 rounded-2xl p-6 flex flex-col min-w-0 lg:min-h-0 lg:overflow-hidden">
          <h2 className="text-2xl font-bold">Araç asistanı</h2>

          <ChatPanel setAraclar={araclariGuncelle} seciliArac={seciliArac} />
        </section>

        <section className="bg-white border border-slate-200 rounded-2xl p-6 min-w-0 lg:min-h-0 lg:overflow-y-auto">
          <RecommendationPanel
            araclar={araclar}
            seciliArac={seciliArac}
            onSelect={setSeciliArac}
          />
        </section>
      </main>
    </div>
  );
}

export default App;
