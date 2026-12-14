# Monitorovanie teploty vo výrobnom procese

Aplikácia generuje **75 náhodných teplôt** (20 až 100 °C). Vykonáva štyri operácie: minimum, maximum, aritmetický priemer a zoradenie. Pre každú hodnotu počíta `Tnová = T × k + 5` a zobrazuje pôvodné aj vypočítané hodnoty v spoločnom grafe. Umožňuje tiež výpočet pre jednu ľubovoľnú vstupnú teplotu.

## Spustenie

```
py -m pip install -r requirements.txt
py main.py
```

## Vytvorenie EXE (Windows)

Spustite `build_exe.bat`. Výsledok bude v `dist/TeplotaMonitor.exe`. EXE treba vytvoriť vo Windows.

## Odovzdanie

Nahrajte zdrojové súbory na GitHub. Odkaz na repozitár vložte do textového súboru a odovzdajte cez Moodle. Na cvičenie prineste projekt a EXE na USB kľúči.
