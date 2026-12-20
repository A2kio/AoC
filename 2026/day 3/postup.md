# Den 3 – čtverce stromů

**Část 1 – rovné čtverce.** Počítám čtverce, které mají `#` ve všech čtyřech rozích.

- Jdu řádek po řádku. Dva stromy v jednom řádku (`X` vlevo, `x` vpravo) jsou horní rohy, `dist = x - X`.
- Spodní rohy jsou přímo pod nimi: `f[y+dist][X]` a `f[y+dist][x]`. Předtím kontroluju `y+dist < len(f)`, jinak index out of range.
- Nejdřív jsem porovnával jen se sousedním stromem (`prev`) a měl jsem tam `- 1`, které schovávalo jinou chybu. Ve mřížce `#.#.#` mi chyběl velký čtverec, protože jsem nikdy neporovnal první a poslední strom.
- Řešení: seznam `listofX` všech stromů v řádku, na začátku řádku prázdný. Každý nový strom porovnám se všemi předchozími.
- Testy: mřížka 5×5 plná `#` → 30, `#.#.#` → 5.

**Část 2 – i natočené čtverce.**

- Nejdřív si uložím souřadnice všech stromů jako dvojice `(y, x)`.
- Každé dva stromy beru jako jednu stranu čtverce. Rozdíl mezi nimi je `dy`, `dx`.
- Další dva rohy dostanu otočením té strany o 90°: k oběma bodům přičtu `(dx, -dy)`.
- Zkontroluju, že oba nové body jsou v mřížce a jsou na nich stromy.
- Každý čtverec takhle najdu 4×, takže výsledek dělím 4.
