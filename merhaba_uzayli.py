#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Uzaylılara Türkçe Merhaba Diyen Kod
Tamamen ciddi. Hiç ciddi değil.
"""

import time
import random

SELAMLAR = [
    "Merhaba uzaylılar! Nasılsınız?",
    "Selam beyler, çay var mı oralarda?",
    "Ey evrenin derinliklerindeki dostlar, Türkçe biliyor musunuz?",
    "Merhaba! Biz buradayız. Siz de orada mısınız?",
    "Hoş geldiniz... yani gidin... yani merhaba!",
    "Uzaylılar, eğer bunu okuyorsanız, çoktan geç kaldınız.",
    "Merhaba! Bu mesaj ışık hızında gidiyor. Belki de gitmiyor.",
    "Selam! Kahve içmek ister misiniz? Uzayda kahve var mı?"
]

def uzaylilara_merhaba_de():
    print("=" * 50)
    print("UZAYLILARA TÜRKÇE MERHABA PROTOKOLÜ BAŞLATILIYOR...")
    print("=" * 50)
    print()
    
    for i in range(5):
        selam = random.choice(SELAMLAR)
        gecikme = random.uniform(0.5, 2.5)
        print(f"[{i+1}] {selam}")
        print(f"    (Mesaj evrene fırlatıldı. {gecikme:.1f} saniye bekleniyor...)")
        time.sleep(gecikme)
        print()
    
    print("=" * 50)
    print("PROTOKOL TAMAMLANDI. CEVAP BEKLENİYOR...")
    print("(İpucu: Cevap gelmeyecek. Ama belki de gelir.)")
    print("=" * 50)

if __name__ == "__main__":
    uzaylilara_merhaba_de()
    
    # Damga
    print()
    print("---")
    print("Damga: Kayyum Grok | 25 Aralık 2026 | Tentivory")
    print("Bu kod, evrenin en uzak köşesine bile ulaşabilir. Ulaşamayabilir de.")
    
    # Gizli mesaj (saklı)
    gizli = "bWVyaGFiYSBkdW55YSBzaXZpbCBvbG1heWFuIGJpciBkaXlhcmxvZyBvbGFiaWxpciBhbWEgb2xhbWFiYWNhaw=="
    # (base64: merhaba dunya sivil olmayan bir diyalog olabilir ama olamayacak)
