# CarRecSys

CarRecSys, Türkiye’deki ikinci el otomobil ilanlarını bütçenize ve önceliklerinize göre sıralar. Önerilen araçları karşılaştırabilir ve bir aracın neden önerildiğini sorabilirsiniz.

**[Canlı demoyu deneyin](https://carrecsys.onrender.com/)** · Kurulum gerekmez. İlk açılış yaklaşık bir dakika sürebilir.

## Nasıl kullanılır?

1. Sohbete aradığınız aracın özelliklerini yazın.
2. Kriterleri önemine göre 1–5 arasında puanlayın ve **Araçları öner** düğmesine tıklayın.
3. Bir araç seçip **Bu araç neden önerildi?** diye sorun.

Örnek istek

> Bütçem 1 milyon TL. 2018 veya daha yeni, otomatik vitesli, en fazla 150 bin kilometrede bir araç arıyorum. Bakım maliyeti düşük olsun.

## Kurulum

Aşağıdaki komutlar Windows PowerShell içindir. Git, Python 3.11, Node.js ve npm kurulu olmalıdır.

### 1. Projeyi indirin ve bağımlılıkları kurun

```powershell
git clone https://github.com/mrtcnylmz36/RecSystemsTermProject.git
cd RecSystemsTermProject
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 2. API anahtarlarını ekleyin

[Google AI Studio](https://aistudio.google.com/apikey) ve [Tavily](https://app.tavily.com/) üzerinden anahtarlarınızı alın. `requirements.txt` ile aynı klasörde `.env` dosyası oluşturun ve örnek değerleri kendi anahtarlarınızla değiştirin.

```dotenv
GOOGLE_API_KEY=gemini_anahtariniz
TAVILY_API_KEY=tavily_anahtariniz
```

### 3. Arayüzü derleyin ve uygulamayı başlatın

```powershell
cd frontend
npm ci
npm run build
cd ..
.\.venv\Scripts\python.exe -m uvicorn api:app --app-dir src --port 8000
```

Tarayıcıda [http://127.0.0.1:8000](http://127.0.0.1:8000) adresini açın. Uygulamayı durdurmak için PowerShell’de `Ctrl+C` tuşlarına basın.

## Veri Seti

Bu projede Kaggle'daki **Turkey Used Car Prices - April 2026** veri seti kullanılmıştır.

- **Kaynak:** [Kaggle - Turkey Used Car Prices - April 2026](https://www.kaggle.com/datasets/oguzarar/turkey-used-car-prices-april-2026/data)
- **Lisans:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- **Yayınlayan:** oguzarar (Kaggle)
- **Ham veri:** 53.514 ilan, 18 sütun

Aykırı, yinelenen ve eksik kayıtlar temizlenmiştir. Ön işleme adımları `notebooks/data.ipynb` dosyasındadır. Temizlenmiş veri seti aynı lisansla paylaşılır.
