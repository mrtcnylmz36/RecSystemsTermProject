function CriteriaPanel({ kriterler, puanlar, setPuanlar }) {
  return (
    <div className="rounded-xl border border-slate-200 p-4 space-y-4">
      <h3 className="font-semibold text-lg">Kriterlerin önem dereceleri</h3>

      <p className="text-sm text-slate-500">
        Kriterleri önemlerine göre 1 ile 5 arasında puanlayın.
      </p>

      {Object.entries(kriterler).map(([alan, etiket]) => (
        <div key={alan} className="flex items-center justify-between">
          <span className="text-sm">{etiket}</span>

          <div className="rating rating-sm">
            {[0, 1, 2, 3, 4, 5].map((puan) => (
              <input
                key={puan}
                type="radio"
                name={alan}
                aria-label={puan === 0 ? "Puanlanmamış" : `${puan} puan`}
                className={
                  puan === 0 ? "rating-hidden" : "mask mask-star-2 bg-teal-600"
                }
                checked={(puanlar[alan] ?? 0) === puan}
                onChange={() =>
                  setPuanlar((previous) => ({
                    ...previous,
                    [alan]: puan === 0 ? null : puan,
                  }))
                }
              />
            ))}
          </div>
        </div>
      ))}
    </div>
  );
}

export default CriteriaPanel;
