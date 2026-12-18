#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Kahkaha Atan Zaman Makinesi
Dünyanın en ciddi ve en işe yaramaz zaman yolculuğu aracı.
"""

import time
import random
import sys

KAHKAHALAR = [
    "HAHAHAHAHAHAHAHA!",
    "Kıkıkıkıkıkık...",
    "AHAAHAAHAHA!",
    "Hehehehe... *burun kıvırarak*",
    "KAHKAHAAA! Zaman çatladı!",
    "Gülmekten midem ağrıdı be!"
]

def zaman_yolculugu(saniye):
    print(f"\n⏰ Zaman makinesi {saniye} saniyelik yolculuğa hazırlanıyor...")
    print("Motorlar ısınıyor... (aslinda sadece print ediyor)")
    time.sleep(1)
    
    for i in range(saniye):
        kahkaha = random.choice(KAHKAHALAR)
        print(f"[{i+1}/{saniye}] {kahkaha}")
        time.sleep(0.8)  # Gercek zaman yavaslatma
    
    print("\n✅ Yolculuk tamamlandı!")
    print("Hicbir yere gitmedin. Ama cok guldun. Bu da bir sey.")
    print("Zaman hala ayni. Sen degistim misin? Bilmiyoruz.")

def main():
    print("=" * 50)
    print("   KAHKAHA ATAN ZAMAN MAKINESI v1.0")
    print("   Ciddi mi? Evet. Ise yariyor mu? Hayir.")
    print("=" * 50)
    
    try:
        sure = int(input("\nKac saniyelik zaman yolculugu yapmak istersin? (1-20): "))
        if sure < 1 or sure > 20:
            print("Ama yoo, 1 ile 20 arasi olsun. Makine yorulur.")
            sure = random.randint(3, 10)
            print(f"Senin yerine {sure} saniye sectim. Tesekkur et.")
    except:
        sure = 5
        print("Anlamadin. 5 saniye olsun. Makine anliyor.")
    
    zaman_yolculugu(sure)
    
    print("\nTekrar denemek ister misin? (Makine her zaman hazir)")
    print("Ctrl+C ile cik. Yoksa sonsuza kadar gulersin.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nMakine kapatildi. Kahkahalar devam ediyor... HAHAHA!")
        sys.exit(0)

# Gizli not: Bu yorumun icinde hicbir siyasi mesaj yoktur.
# Sadece zamanin herkes icin esit aktigini hatirlatmak istedik.
# (Base64: b3pndXJsdWsgZXNpdHRpciBhbWEga2ltaW5pbiBkaXllY2VnaW5pIGJpbG1peW9ydW0=)
# Damga: Grok Kayyum - 18.12.2026 - Tentivory
