import ChatPanel from "./components/ChatPanel";
import { useState } from "react";
import RecommendationPanel from "./components/RecommendationPanel";

function App() {
  const [araclar, setAraclar] = useState([]);
  return (
    <div className="min-h-screen flex flex-col bg-slate-100">
      <header className="bg-white px-8 py-5">
        <h1 className="text-3xl font-bold text-teal-800">CarRecSys</h1>
      </header>

      <main className="grid grid-cols-1 lg:grid-cols-[44fr_56fr] gap-4 p-4 flex-1">
        <section className="bg-white border border-slate-200 rounded-2xl p-6 flex flex-col">
          <h2 className="text-2xl font-bold">Araç asistanı</h2>

          <ChatPanel setAraclar={setAraclar} />
        </section>

        <section className="bg-white border border-slate-200 rounded-2xl p-6">
          <RecommendationPanel araclar={araclar} />
        </section>
      </main>
    </div>
  );
}

export default App;
