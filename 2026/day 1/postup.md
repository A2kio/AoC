# Den 1 – ID

**Část 1.** Spočítám, kolikrát se každé ID objeví, seřadím podle počtu a vynásobím 3 nejméně častá.

- Původně jsem nová ID začínal na 0 místo 1. Pořadí to nerozbilo, ale počty byly špatně.
- Naučil jsem se `d[x] = d.get(x, 0) + 1`. `get` nic nevytváří, jen vrátí výchozí hodnotu, když klíč chybí. Zápis dělá `d[x] = ...`.
- `sorted(d.items(), key=lambda kv: kv[1])` řadí dvojice (ID, počet) podle počtu. `lambda` je malá funkce bez jména, `sorted` ji zavolá na každou položku.
- `for id_, _ in ...` rozbalí dvojici. `_` znamená „tuhle hodnotu nepotřebuju“.
- `result` začíná na 1, protože násobím. Proměnné nepojmenovávám `sum` ani `id`, přepsal bych vestavěné funkce.

**Část 2.** Stejné, jen beru 3 nejčastější: stačilo přidat `reverse=True`.
