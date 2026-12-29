function VehicleCard({ arac, secili, onSelect, gorsel }) {
  return (
    <div
      className={`card lg:card-side border transition-colors overflow-hidden ${
        secili ? "border-teal-600 bg-teal-50" : "border-slate-200 bg-white"
      }`}
    >
      <div className="relative w-full lg:w-2/5 shrink-0 overflow-hidden">
        <img
          src={gorsel}
          alt="Temsili otomobil görseli"
          className="w-full h-44 object-cover lg:absolute lg:inset-0 lg:h-full"
        />

        <span className="absolute bottom-2 left-2 bg-white/90 rounded-md px-2 py-1 text-xs">
          Temsili görsel
        </span>
      </div>
      <div className="card-body min-w-0">
        <h3 className="card-title">
          {arac.marka} {arac.seri}
        </h3>

        <p>{arac.model}</p>

        <div className="flex flex-wrap gap-3 text-sm text-slate-500">
          <span>{arac.yil}</span>
          <span>{arac.kilometre?.toLocaleString("tr-TR")} km</span>
          <span>{arac.vites_tipi}</span>
        </div>

        <p className="text-xl font-bold text-teal-700">
          {arac.fiyat?.toLocaleString("tr-TR")} TL
        </p>

        <div className="flex flex-wrap gap-2">
          <span className="badge">WSM: {arac.genel_wsm_puani?.toFixed(2)}</span>

          <span className="badge badge-success">
            Kapsama: %{(arac.kapsama * 100).toFixed(0)}
          </span>
        </div>
        <button
          className={`btn w-full ${
            secili ? "bg-teal-700 text-white" : "btn-outline"
          }`}
          onClick={() => onSelect(arac)}
          aria-pressed={secili}
        >
          {secili ? "Seçildi" : "Aracı seç"}
        </button>
      </div>
    </div>
  );
}

export default VehicleCard;
