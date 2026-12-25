# ADIM 2 — Geçen haftanın filtreleri canlı görüntüde. 0-5 filtre seçer, q çıkar.
import time

from src.core import islemler as F
from src.core.efektler import FpsSayaci, yaz
from src.gui.kaynak import goster, kareler

KAYNAK = "ornek/oda.mp4"                     # kameran yoksa: "ornek/oda.mp4"

# YAZ: FILTRELER sözlüğü   "tuş": ("Ad", fonksiyon)
# YAZ: for kare in kareler(KAYNAK): seçili filtreyi uygula, göster, tuşa bak
FILTRELER = {
    "0": ("Normal", lambda k: k),
    "1": ("Gri", F.gri),
    "2": ("Negatif", F.negatif),
    "3": ("Sepya", F.sepya),
    "4": ("Kenar", F.kenar),
    "5": ("Eşik", F.esik),
    "6": ("Pop Art", F.popart),
    "7": ("RGB Glitch", F.rgb_glitch),
    "8": ("Neon", F.neon),
    "9": ("Thermal", F.thermal),
    "a": ("Vintage", F.vintage),
    "b": ("Stencil", F.stencil),
    "c": ("Duotone", F.duotone),
    "d": ("Pixel Art", F.pixelart),
    "e": ("Solarize", F.solarize),
    "f": ("Comic", F.comic),
    "g": ("Dream Blur", F.dream),
    "h": ("Kaleidoscope", F.kaleidoscope), 
    "i": ("Genç Fenerli", F.genc_fenerli),
}
secili = "0" 
fps = FpsSayaci() 
for kare in kareler(KAYNAK):
    ad, filtre = FILTRELER[secili] 
    hiz = fps.tik(time.perf_counter()) 
    ekran = yaz(filtre(kare), f"{ad} {hiz:.0f} FPS") 
    tus = goster("Filtreler", ekran) 
    if tus == "q":
        break 
    if tus in FILTRELER: 
        secili = tus

