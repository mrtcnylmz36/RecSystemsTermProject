function VehicleCard({ arac, secili, onSelect }) {
  return (
    <div
      className={`card border transition-colors ${
        secili ? "border-teal-600 bg-teal-50" : "border-slate-200 bg-white"
      }`}
    >
      <div className="card-body">
        <h3 className="card-title">
          {arac.marka} {arac.seri}
        </h3>

        <p>{arac.model}</p>

        <div className="flex gap-3 text-sm text-slate-500">
          <span>{arac.yil}</span>
          <span>{arac.kilometre?.toLocaleString("tr-TR")} km</span>
          <span>{arac.vites_tipi}</span>
        </div>

        <p className="text-xl font-bold text-teal-700">
          {arac.fiyat?.toLocaleString("tr-TR")} TL
        </p>

        <div className="flex gap-2">
          <span className="badge">WSM: {arac.genel_wsm_puani?.toFixed(2)}</span>

          <span className="badge badge-success">
            Kapsama: %{(arac.kapsama * 100).toFixed(0)}
          </span>
        </div>
      </div>
      <button
        className={`btn ${secili ? "bg-teal-700 text-white" : "btn-outline"}`}
        onClick={() => onSelect(arac)}
        aria-pressed={secili}
      >
        {secili ? "Seçildi" : "Aracı seç"}
      </button>
    </div>
  );
}

export default VehicleCard;
