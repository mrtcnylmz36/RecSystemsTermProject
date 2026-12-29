import VehicleCard from "./VehicleCard";

function RecommendationPanel({ araclar, seciliArac, onSelect }) {
  return (
    <div className="flex flex-col gap-4">
      {araclar.length === 0 ? (
        <p className="text-slate-500">Araç önerileri burada gösterilecek.</p>
      ) : (
        araclar.map((arac, index) => (
          <VehicleCard
            key={index}
            arac={arac}
            secili={seciliArac === arac}
            onSelect={onSelect}
            gorsel={`/images/ornek-arac-${index + 1}.png`}
          />
        ))
      )}
    </div>
  );
}

export default RecommendationPanel;
