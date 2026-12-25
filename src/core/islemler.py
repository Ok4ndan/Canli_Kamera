# Çekirdek katman — SAF görüntü işlemleri. Arayüz (Tkinter) bilmez; sadece
# numpy dizileriyle çalışır: her görüntü (yükseklik, genişlik, 3) biçiminde,
# değerler 0–255 (uint8). Böylece her işlem tek başına test edilebilir.
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import cv2

# ----------------------------------------------------------- yükle / kaydet
def yukle(yol: str) -> np.ndarray:
    """Dosyadan oku, RGB'ye çevir, numpy dizisi döndür."""
    return np.array(Image.open(yol).convert("RGB"))


def kaydet(d: np.ndarray, yol: str) -> None:
    """numpy dizisini dosyaya yaz."""
    Image.fromarray(d.astype(np.uint8)).save(yol)


# ====================================================================
# PİKSELDEN KENDİMİZ (numpy) — filtrenin içinde ne olduğunu görürüz
# ====================================================================
def gri(d: np.ndarray) -> np.ndarray:
    """Gri tonlama. Göz yeşili en çok, maviyi en az görür; bu yüzden
    ağırlıklı ortalama: 0.299·R + 0.587·G + 0.114·B."""
    g = 0.299 * d[:, :, 0] + 0.587 * d[:, :, 1] + 0.114 * d[:, :, 2]
    g = g.astype(np.uint8)
    return np.stack([g, g, g], axis=2)   # üç kanala kopyala (gri de RGB'dir)


def parlaklik(d: np.ndarray, miktar: int) -> np.ndarray:
    """Her piksele 'miktar' ekle/çıkar. 0–255 dışına taşmayı 'clip' önler
    (yoksa 260 değeri 4'e döner = beyaz yerine siyah noktalar)."""
    sonuc = d.astype(np.int16) + miktar
    return np.clip(sonuc, 0, 255).astype(np.uint8)


def negatif(d: np.ndarray) -> np.ndarray:
    """Negatif: her değeri 255'ten çıkar. Siyah↔beyaz, renkler tersine döner."""
    return (255 - d).astype(np.uint8)


def esik(d: np.ndarray, t: int = 128) -> np.ndarray:
    """Eşikleme: önce gri yap, sonra her piksel t'den büyükse BEYAZ değilse SİYAH.
    Fotoğrafı saf siyah-beyaza indirger (ara ton yok)."""
    g = gri(d)[:, :, 0]
    bw = np.where(g >= t, 255, 0).astype(np.uint8)
    return np.stack([bw, bw, bw], axis=2)


def sepya(d: np.ndarray) -> np.ndarray:
    """Sepya (eski fotoğraf tonu): her kanalı üç kanalın ağırlıklı toplamıyla
    yeniden hesapla. Bir 'renk karıştırma' örneği."""
    r, g, b = d[:, :, 0], d[:, :, 1], d[:, :, 2]
    yr = 0.393 * r + 0.769 * g + 0.189 * b
    yg = 0.349 * r + 0.686 * g + 0.168 * b
    yb = 0.272 * r + 0.534 * g + 0.131 * b
    out = np.stack([yr, yg, yb], axis=2)
    return np.clip(out, 0, 255).astype(np.uint8)


def dondur(d: np.ndarray) -> np.ndarray:
    """90° saat yönünde döndür. Dikkat: TEK BİR piksel değeri bile DEĞİŞMEZ —
    sadece piksellerin YERİ değişir (satırlar sütun olur). Renk filtreleri
    değeri değiştirir, bu ise yalnızca dizilimi değiştirir. np.rot90 varsayılan
    olarak sola döndürür; k=-1 ile sağa (saat yönü) döndürürüz. .copy() ile
    diziyi yeniden bitişik (contiguous) yaparız ki Pillow sorunsuz göstersin."""
    return np.rot90(d, k=-1).copy()


def aynala(d: np.ndarray) -> np.ndarray:
    """Yatay aynalama (sağ-sol ters çevir). Döndür gibi GEOMETRİK bir işlem:
    piksel değerleri hiç değişmez, sadece her satır ters çevrilir (ilk sütun
    son sütun olur). np.fliplr tam da bunu yapar; .copy() ile dizi bitişik kalır."""
    return np.fliplr(d).copy()


# ====================================================================
# HAZIR KÜTÜPHANE (Pillow) — zor filtreleri tek satırla ekleriz
# ====================================================================
def bulanik(d: np.ndarray, yaricap: float = 3) -> np.ndarray:
    """Bulanıklaştırma (Gauss). Her piksel komşularının ortalamasına kayar;
    Pillow bu matematiği bizim için yapar."""
    im = Image.fromarray(d).filter(ImageFilter.GaussianBlur(yaricap))
    return np.array(im)


def kenar(d: np.ndarray) -> np.ndarray:
    """Kenar bulma: komşu pikseller arasındaki ani değişimleri işaretler.
    Pillow'un FIND_EDGES filtresiyle; sonuç tek kanalı üçe kopyalanır."""
    im = Image.fromarray(d).convert("L").filter(ImageFilter.FIND_EDGES)
    k = np.array(im).astype(np.uint8)
    return np.stack([k, k, k], axis=2)


def keskinlestir(d: np.ndarray) -> np.ndarray:
    """Keskinleştirme. Bulanığın TERSİ: komşu pikseller arası farkları artırır,
    böylece kenarlar/ayrıntılar daha net görünür. Zor matematiği yine Pillow
    yapar (ImageFilter.SHARPEN) — tek satırda çağırırız."""
    im = Image.fromarray(d).filter(ImageFilter.SHARPEN)
    return np.array(im)


def damga(d: np.ndarray, metin: str = "© Foto Filtre") -> np.ndarray:
    """Görüntünün sağ-alt köşesine yarı saydam bir metin DAMGASI basar.
    Fikir: ayrı bir şeffaf 'katman'a yaz, sonra iki katmanı üst üste bindir
    (alpha_composite). Böylece damga yarı saydam görünür — altındaki foto sezilir."""
    im = Image.fromarray(d.astype(np.uint8)).convert("RGBA")
    h, w = d.shape[0], d.shape[1]
    punto = max(14, w // 16)
    try:
        font = ImageFont.truetype("arialbd.ttf", punto)
    except OSError:
        font = ImageFont.load_default()

    katman = Image.new("RGBA", im.size, (0, 0, 0, 0))     # tamamen şeffaf
    ciz = ImageDraw.Draw(katman)
    sol, ust, sag, alt = ciz.textbbox((0, 0), metin, font=font)
    tw, th = sag - sol, alt - ust
    pay = punto // 3
    x, y = w - tw - 2 * pay - 6, h - th - 2 * pay - 6
    ciz.rectangle([x - pay, y - pay, x + tw + pay, y + th + pay],
                  fill=(0, 0, 0, 110))                     # yarı saydam koyu şerit
    ciz.text((x - sol, y - ust), metin, fill=(255, 255, 255, 235), font=font)

    return np.array(Image.alpha_composite(im, katman).convert("RGB"))

def popart(kare):
    k = kare[::2, ::2]

    ust = np.hstack([k, 255 - k])

    alt = np.hstack([
        k[:, :, [1, 2, 0]],
        k[:, :, [2, 0, 1]]
    ])

    return cv2.resize(
        np.vstack([ust, alt]),
        (kare.shape[1], kare.shape[0])
    )


def rgb_glitch(kare, t=0):
    r, g, b = cv2.split(kare)

    kayma = int(8 + 5 * np.sin(t * 3))

    r = np.roll(r, kayma, axis=1)
    b = np.roll(b, -kayma, axis=1)

    return cv2.merge([r, g, b])


def neon(kare, t=0):
    k = kare.astype(np.float32)

    out = k.copy()
    out[:, :, 0] *= 1.7
    out[:, :, 1] *= 0.7
    out[:, :, 2] *= 1.8

    return np.clip(out, 0, 255).astype(np.uint8)


def thermal(kare):
    gray = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)
    return cv2.applyColorMap(gray, cv2.COLORMAP_JET)


def vintage(kare):
    k = kare.astype(np.float32)

    matris = np.array([
        [0.393, 0.769, 0.189],
        [0.349, 0.686, 0.168],
        [0.272, 0.534, 0.131]
    ])

    return np.clip(k @ matris.T, 0, 255).astype(np.uint8)


def stencil(kare):
    gray = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)

    _, sonuc = cv2.threshold(
        gray, 120, 255, cv2.THRESH_BINARY
    )

    return cv2.cvtColor(sonuc, cv2.COLOR_GRAY2RGB)


def duotone(kare):
    gray = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)

    koyu = np.array([30, 10, 100])
    acik = np.array([255, 100, 180])

    x = gray.astype(np.float32)[..., None] / 255

    return np.clip(
        koyu + x * (acik - koyu), 0, 255
    ).astype(np.uint8)


def pixelart(kare):
    h, w = kare.shape[:2]

    kucuk = cv2.resize(
        kare,
        (max(1, w // 12), max(1, h // 12))
    )

    return cv2.resize(
        kucuk, (w, h),
        interpolation=cv2.INTER_NEAREST
    )


def solarize(kare):
    sonuc = kare.copy()
    maske = sonuc > 128
    sonuc[maske] = 255 - sonuc[maske]
    return sonuc


def comic(kare):
    renk = cv2.bilateralFilter(kare, 9, 250, 250)

    gray = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)

    kenar = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        9, 7
    )

    return cv2.bitwise_and(renk, renk, mask=kenar)


def dream(kare):
    blur = cv2.GaussianBlur(kare, (0, 0), 8)

    return cv2.addWeighted(kare, 0.65, blur, 0.65, 0)


def kaleidoscope(kare):
    h, w = kare.shape[:2]

    sol = cv2.flip(kare, 1)
    ust = cv2.flip(kare, 0)

    a = np.hstack([kare, sol])
    b = np.hstack([ust, cv2.flip(sol, 0)])

    sonuc = np.vstack([a, b])

    return cv2.resize(sonuc, (w, h))

def genc_fenerli(kare):
    import cv2
    import numpy as np

    # Görüntüyü gri tona dönüştür
    gri = cv2.cvtColor(
        kare, cv2.COLOR_RGB2GRAY
    )

    # Lacivert ve sarı renkler
    lacivert = np.array([0, 35, 110], dtype=np.float32)
    sari = np.array([255, 220, 0], dtype=np.float32)

    # Parlaklık oranı
    oran = gri.astype(np.float32)[..., None] / 255.0

    # İki renk arasında geçiş
    sonuc = lacivert + oran * (sari - lacivert)

    return np.clip(sonuc, 0, 255).astype(np.uint8)