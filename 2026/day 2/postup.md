# Den 2 – robot a barvy `roygbv`

**Část 1.** Robot jde po nekonečné cestě `roygbv...` vždy dopředu k další zastávce dané barvy.

- První pokus procházel cestu místo programu, takže se ztratilo pořadí instrukcí.
- Druhý pokus procházel program, ale robot se nehýbal – hledal pokaždé od začátku cesty.
- Funkční verze: pamatuju si `prev` (kde robot stojí), hledám jen před ním a přičítám `x - prev`.
- Druhý přístup bez chození: barvy se opakují po 6, takže když je cíl před robotem, je to `current - prev`, jinak `6 + current - prev`. Stejná barva dá 6.
- `.strip()` je nutný, jinak se nový řádek na konci počítá jako instrukce.

**Část 2.** Písmena smím přeházet a chci co nejdelší cestu. Nejdelší krok je na stejnou barvu (6), pak na barvu o jednu zpátky (5). Takže spočítám písmena a beru barvy v pořadí r, v, b, g, y, o.

- Každá barva = první krok na ni `(i - prev - 1) % 6 + 1` + zbytek `6 * (count - 1)`.
- Můj input neměl `g`, takže pevná pětka nefungovala a `counts["g"]` padalo. Řešení: `.get(barva, 0)` a prázdné barvy přeskočit.
- Zasekl jsem se na prohozených argumentech: s `part_two(f, listPath)` počítala funkce cestu místo inputu (35995). Správně `part_two("roygbv", f)`.
- Test: `rybryb` → 32.
