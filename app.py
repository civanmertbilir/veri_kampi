# Java'daki HashMap'in Python karşılığı: Sözlük (Dictionary)
aidat_sistemi = {
    "Daire 1": "Ödendi",
    "Daire 2": "Bekliyor",
    "Daire 3": "Ödendi"
}

# Java'daki System.out.println() yerine sadece print()
print("Daire 2'nin aidat durumu:", aidat_sistemi["Daire 2"])

# Java'daki o uzun döngüler yerine Python'da çok sade bir for döngüsü
print("\n--- Tüm Apartman Durumu ---")
for daire, durum in aidat_sistemi.items():
    print(f"{daire} -> {durum}")