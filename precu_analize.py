import random

# 1. Programmas virsraksts ar simbolu atkārtošanu
print("=" * 40)
print("       PREČU CENU ANALĪZE")
print("=" * 40)

# 2. Divi tukši saraksti
preces = []
cenas = []

# 3., 4. un 5. Datu ievade (3 reizes), pārbaude un saglabāšana
for i in range(3):
    nosaukums = input(f"\nIevadi {i+1}. preces nosaukumu: ")
    cena = float(input(f"Ievadi preces '{nosaukums}' cenu (EUR): "))
    
    if cena > 0:
        preces.append(nosaukums)
        cenas.append(cena)
    else:
        print("Kļūda: Cenai jābūt lielākai par 0! Prece netika pievienota.")

# 9. Pārbaude, vai ir vismaz viena derīga prece
if len(preces) > 0:
    # 6. Aprēķini
    kopeja_cena = sum(cenas)
    videja_cena = kopeja_cena / len(cenas)
    augstaka_cena = max(cenas)
    zemaka_cena = min(cenas)

    # 7. Pirkuma kategorijas noteikšana
    if kopeja_cena >= 100:
        kategorija = "dārgs pirkums"
    elif kopeja_cena >= 50:
        kategorija = "vidēji dārgs pirkums"
    else:
        kategorija = "lēts pirkums"

    # 8. Nejauši izvēlēta prece
    nejausa_prece = random.choice(preces)

    # 9. Pārskatāma atskaite ar f-string, \n un \t
    print("\n" + "=" * 40)
    print(f"ATSKAITE PAR PIRKUMU:\n"
          f"\tIegādātās preces: {', '.join(preces)}\n"
          f"\tKopējā cena: {kopeja_cena:.2f} EUR\n"
          f"\tVidējā cena: {videja_cena:.2f} EUR\n"
          f"\tAugstākā cena: {augstaka_cena:.2f} EUR\n"
          f"\tZemākā cena: {zemaka_cena:.2f} EUR\n"
          f"\tPirkuma kategorija: {kategorija}\n"
          f"\tNejauši izvēlētā prece: {nejausa_prece}")
    print("=" * 40)
else:
    print("\nNav nevienas derīgas preces, tāpēc aprēķini netiek veikti.")