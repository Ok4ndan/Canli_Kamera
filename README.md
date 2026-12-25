# Canlı Kamera Atölyesi

Python, OpenCV ve NumPy kullanılarak geliştirilen bu proje; kamera veya video görüntüsü üzerinde gerçek zamanlı görüntü işleme, görsel efektler, hareket algılama ve renk tabanlı görünmezlik pelerini uygulamalarını bir araya getirir.

Proje, adım adım ilerleyen küçük uygulamalardan ve bunları destekleyen ortak modüllerden oluşur. Bilgisayarınızda kamera bulunmasa bile `ornek/oda.mp4` videosu üzerinden çalıştırılabilir.

## Özellikler

- **Kamera ve video görüntüleme:** Kameradan veya video dosyasından kareleri okuyup pencerede gösterme.
- **Görüntü filtreleri:** Gri tonlama, negatif, sepya, eşikleme, kenar bulma, bulanıklaştırma, keskinleştirme ve diğer efektler.
- **Görsel efektler:** Pop Art, RGB Glitch, Neon, Thermal, Vintage, Stencil, Duotone, Pixel Art, Solarize, Comic, Dream Blur ve Kaleidoscope.
- **Hareket algılama:** Ardışık kareleri karşılaştırarak hareketi belirleme, hareket alanını çerçeveleme ve belirli aralıklarla alarm/kayıt oluşturma.
- **Görünmezlik pelerini:** Seçilen renge ait alanı maskeleyerek önceden alınmış arka plan görüntüsüyle değiştirme.
- **Kişisel efekt geliştirme:** Kendi görüntü efektlerinizi ekleyip uygulama içinde sırayla deneyebilme.
- **Kontrol betiği:** Temel görüntü işleme fonksiyonlarını kamera gerektirmeden denetleme.

## Kullanılan Teknolojiler

- Python
- OpenCV (`opencv-python`)
- NumPy
- Pillow
- pytest

## Proje Yapısı

```text
CanlıKamera/
├── adim1_kamera.py          # Kamera/video görüntüsünü açma
├── adim2_filtreler.py       # Klavye ile filtre seçimi
├── adim3_hareket.py         # Hareket algılama ve alarm kayıtları
├── adim4_pelerin.py         # Renk tabanlı görünmezlik pelerini
├── adim5_efektim.py         # Kişisel efektleri sırayla çalıştırma
├── kontrol.py               # Fonksiyonların otomatik kontrolü
├── gereksinimler.txt        # Python bağımlılıkları
├── OKU-BENI.txt             # Atölye yönergeleri
├── ornek/
│   └── oda.mp4              # Kamera yerine kullanılabilen örnek video
├── cekilenler/              # Hareket algılandığında kaydedilen görüntüler
└── src/
    ├── core/
    │   ├── islemler.py      # Temel görüntü işleme ve filtre fonksiyonları
    │   ├── efektler.py      # FPS, hareket algılama, alarm ve pelerin işlemleri
    │   └── benim_efektim.py # Kişisel efekt fonksiyonları
    └── gui/
        └── kaynak.py        # Kamera/video karelerini okuma ve gösterme
```

## Kurulum

### 1. Depoyu bilgisayarınıza alın

GitHub üzerinden klonladıktan sonra proje klasörüne geçin:

```bash
git clone <REPOSITORY_URL>
cd CanlıKamera
```

Depoyu henüz GitHub'a yüklemediyseniz ZIP dosyasını çıkartıp `CanlıKamera` klasörünü açmanız da yeterlidir.

### 2. Sanal ortam oluşturun (önerilir)

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

PowerShell sanal ortam çalıştırma izni nedeniyle hata verirse geçici olarak şu komutu kullanabilirsiniz:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### 3. Gerekli paketleri yükleyin

```bash
python -m pip install --upgrade pip
python -m pip install -r gereksinimler.txt
```

## Çalıştırma

Komutları **projenin ana klasöründe** (`CanlıKamera/`) çalıştırın. Böylece `ornek/oda.mp4` ve `src` yolları doğru şekilde bulunur.

### Adım 1 — Kamera veya video görüntüsü

```bash
python adim1_kamera.py
```

### Adım 2 — Görüntü filtreleri

```bash
python adim2_filtreler.py
```

Filtre seçmek için görüntü penceresi etkinken aşağıdaki tuşları kullanın:

| Tuş | Efekt |
|---|---|
| `0` | Normal |
| `1` | Gri |
| `2` | Negatif |
| `3` | Sepya |
| `4` | Kenar |
| `5` | Eşik |
| `6` | Pop Art |
| `7` | RGB Glitch |
| `8` | Neon |
| `9` | Thermal |
| `a` | Vintage |
| `b` | Stencil |
| `c` | Duotone |
| `d` | Pixel Art |
| `e` | Solarize |
| `f` | Comic |
| `g` | Dream Blur |
| `h` | Kaleidoscope |
| `i` | Genç Fenerli |

### Adım 3 — Hareket algılama

```bash
python adim3_hareket.py
```

Uygulama ardışık görüntü karelerini karşılaştırır. Algılanan hareketi görüntü üzerinde çerçeveler ve alarm koşulu oluştuğunda ilgili kareyi `cekilenler/` klasörüne kaydeder.

### Adım 4 — Görünmezlik pelerini

```bash
python adim4_pelerin.py
```

Kullanım sırası:

1. Kullanılacak renkli kumaşı görüntünün ortasındaki seçim alanına tutun.
2. `r` tuşuna basarak rengi seçin.
3. Kumaşı kadrajdan çıkarın.
4. `b` tuşuna basarak boş arka plan görüntüsünü alın.
5. Kumaşla tekrar kadraja girin; seçilen renk alanı arka plan görüntüsüyle değiştirilir.

### Adım 5 — Kendi efektleriniz

```bash
python adim5_efektim.py
```

Efekt fonksiyonları `src/core/benim_efektim.py` dosyasında tutulur. Boşluk tuşu sıradaki efekte geçer.

## Web Kamerası veya Örnek Video Kullanımı

Projedeki uygulamalar varsayılan olarak `ornek/oda.mp4` örnek videosunu kullanır. Bilgisayarınızın varsayılan web kamerasını kullanmak için ilgili `adim*.py` dosyasındaki:

```python
KAYNAK = "ornek/oda.mp4"
```

satırını şu şekilde değiştirin:

```python
KAYNAK = 0
```

`adim1_kamera.py` dosyasında da aynı amaçla `KAYNAK` değişkeni `0` yapılabilir. Birden fazla kamera varsa `0` yerine `1` veya uygun kamera indeksini deneyebilirsiniz.

## Kontroller

Görüntü işleme fonksiyonlarının temel davranışlarını kontrol etmek için:

```bash
python kontrol.py
```

Bu betik kamera açmadan hareket maskesi, hareket oranı, hareket alanı, alarm zamanlaması, renk maskesi, pelerin ve kişisel efekt fonksiyonlarını denetler. Sonuçları `TAMAM`, `HATA` veya `BOŞ` olarak raporlar.

## Kullanım Notları

- Görüntü penceresi açıkken `q` tuşuna basarak ilgili uygulamadan çıkabilirsiniz.
- Kamera yerine örnek video kullanmak için `KAYNAK` değerini değiştirmeden bırakabilirsiniz.
- `cekilenler/` klasörüne hareket algılama sırasında görüntüler kaydedilir. Bu klasör `.gitignore` içinde olduğu için kayıtlar Git'e eklenmez.
- Kamera görüntüsü veya kaydedilen fotoğraflar hassas ya da kişisel içerik barındırabilir. Başka kişileri kaydetmeden önce izin alın; gereksiz kayıtları silin.
- Kamera açılamazsa kameranın başka bir uygulama tarafından kullanılmadığını ve doğru kamera indeksinin seçildiğini kontrol edin.

## Kendi Efektinizi Eklemek

`src/core/benim_efektim.py` dosyasına aşağıdaki kurala uyan bir fonksiyon ekleyebilirsiniz:

```python
def benim_efektim(kare: np.ndarray, t: float) -> np.ndarray:
    sonuc = kare.copy()

    # Görüntü üzerinde işlemlerinizi burada yapın.

    return sonuc
```

Ardından fonksiyonu `EFEKTLER` sözlüğüne ekleyin:

```python
EFEKTLER["Benim Efektim"] = benim_efektim
```

Efekt fonksiyonu:

- Girdi olarak RGB görüntü karesini (`kare`) ve geçen süreyi (`t`) almalıdır.
- Girdi karesiyle aynı yükseklik ve genişlikte bir görüntü döndürmelidir.
- `uint8` veri tipinde NumPy dizisi döndürmelidir.
- Orijinal `kare` dizisini değiştirmemelidir.

