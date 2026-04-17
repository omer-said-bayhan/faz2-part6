import json
import torch
import torch.optim as optim
import torch.nn as nn

# 1. Veri yükleme fonksiyonu düzeltildi
def veri_yukle(dosya_yolu):
    with open(dosya_yolu, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["var_olan_kelimeler"]

# BURAYI KENDİ DOSYA YOLUNLA DEĞİŞTİR:
dosya_adresi = r"C:\Users\HP\Desktop\ömer\projeler\ai öğrenme projeleri\faz2 sinir ağlari\part6\part6.json"

dosyadaki_kelimeler = veri_yukle(dosya_adresi)

word_to_id = {kelime: i for i, kelime in enumerate(dosyadaki_kelimeler)}
kelime_id = {i: kelime for kelime, i in word_to_id.items()}
VOCAB_SIZE = len(dosyadaki_kelimeler)


istenen= input("kelimenizi yazın verisetine bakayım")

if istenen in dosyadaki_kelimeler:
    gelen_id = word_to_id[istenen]
    print("var",gelen_id)

else :
    print( "yok")