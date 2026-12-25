# ADIM 5 — kendi efektin. Tek kural: kare alır, AYNI BOYUTTA kare döndürür (uint8).
# t = program başlayalı geçen saniye; zamanla değişen efektler için.
from __future__ import annotations

import numpy as np
import cv2

def popart(kare: np.ndarray, t: float) -> np.ndarray:
    """Örnek: kareyi küçült, dört köşeye farklı renk sırasıyla koy."""
    k = kare[::2, ::2]
    ust = np.hstack([k, 255 - k])
    alt = np.hstack([k[:, :, [1, 2, 0]], k[:, :, [2, 0, 1]]])
    return np.vstack([ust, alt])


# def efektim(kare: np.ndarray, t: float) -> np.ndarray:
#     sonuc = kare.copy()
#     ...
#     return sonuc
# 2. RGB GLITCH
def rgb_glitch(kare: np.ndarray, t: float) -> np.ndarray:
    r, g, b = cv2.split(kare)
    kayma = int(8 + 5 * np.sin(t * 3))

    r = np.roll(r, kayma, axis=1)
    b = np.roll(b, -kayma, axis=1)

    return cv2.merge([r, g, b])


# 3. NEON CYBERPUNK
def neon(kare: np.ndarray, t: float) -> np.ndarray:
    k = kare.astype(np.float32)
    r, g, b = cv2.split(k)

    out = cv2.merge([
        np.clip(b * 1.7, 0, 255),
        np.clip(g * 0.7, 0, 255),
        np.clip(r * 1.8, 0, 255)
    ])

    return out.astype(np.uint8)


# 4. THERMAL
def thermal(kare: np.ndarray, t: float) -> np.ndarray:
    gray = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)
    return cv2.applyColorMap(gray, cv2.COLORMAP_JET)


# 5. VINTAGE FILM
def vintage(kare: np.ndarray, t: float) -> np.ndarray:
    k = kare.astype(np.float32)

    sepya = np.array([
        [0.393, 0.769, 0.189],
        [0.349, 0.686, 0.168],
        [0.272, 0.534, 0.131]
    ])

    out = k @ sepya.T
    out = np.clip(out, 0, 255)

    return out.astype(np.uint8)


# 6. STENCIL
def stencil(kare: np.ndarray, t: float) -> np.ndarray:
    gray = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)

    _, out = cv2.threshold(
        gray, 120, 255, cv2.THRESH_BINARY
    )

    return cv2.cvtColor(out, cv2.COLOR_GRAY2RGB)


# 7. DUOTONE
def duotone(kare: np.ndarray, t: float) -> np.ndarray:
    gray = cv2.cvtColor(kare, cv2.COLOR_RGB2GRAY)

    koyu = np.array([30, 10, 100])
    acik = np.array([255, 100, 180])

    x = gray.astype(np.float32)[..., None] / 255

    out = koyu + x * (acik - koyu)

    return np.clip(out, 0, 255).astype(np.uint8)


# 8. PIXEL ART
def pixelart(kare: np.ndarray, t: float) -> np.ndarray:
    h, w = kare.shape[:2]

    kucuk = cv2.resize(
        kare,
        (max(1, w // 12), max(1, h // 12)),
        interpolation=cv2.INTER_LINEAR
    )

    return cv2.resize(
        kucuk, (w, h),
        interpolation=cv2.INTER_NEAREST
    )


# 9. SOLARIZE
def solarize(kare: np.ndarray, t: float) -> np.ndarray:
    out = kare.copy()
    maske = out > 128
    out[maske] = 255 - out[maske]

    return out


# 10. COMIC BOOK
def comic(kare: np.ndarray, t: float) -> np.ndarray:
    renk = cv2.bilateralFilter(kare, 9, 250, 250)

    gray = cv2.cvtColor(
        kare, cv2.COLOR_RGB2GRAY
    )

    kenar = cv2.adaptiveThreshold(
        gray, 255,
        cv2.ADAPTIVE_THRESH_MEAN_C,
        cv2.THRESH_BINARY,
        9, 7
    )

    return cv2.bitwise_and(
        renk, renk,
        mask=kenar
    )


# 11. DREAM BLUR
def dream(kare: np.ndarray, t: float) -> np.ndarray:
    blur = cv2.GaussianBlur(kare, (0, 0), 8)

    out = cv2.addWeighted(
        kare, 0.65,
        blur, 0.65,
        0
    )

    return np.clip(out, 0, 255).astype(np.uint8)


# 12. KALEIDOSCOPE
def kaleidoscope(kare: np.ndarray, t: float) -> np.ndarray:
    h, w = kare.shape[:2]

    sol = cv2.flip(kare, 1)
    ust = cv2.flip(kare, 0)

    a = np.hstack([kare, sol])
    b = np.hstack([ust, cv2.flip(sol, 0)])

    sonuc = np.vstack([a, b])

    return cv2.resize(sonuc, (w, h))

# Yeni efektini yazınca buraya ekle: "isim": fonksiyon
EFEKTLER = {"Pop-art": popart,
            "glitch": rgb_glitch,
            "neon": neon,
            "thermal": thermal,
            "vintage": vintage,
            "stencil": stencil,
            "duotone": duotone,
            "pixelart": pixelart,
            "solarize": solarize,
            "comic": comic,
            "dream": dream,
            "kaleidoscope": kaleidoscope}
