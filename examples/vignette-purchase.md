# Test cases: Nákup elektronické dálniční známky

| ID | Title | Type | Priority | Criteria |
|---|---|---|---|---|
| TC-01 | Nabídka obsahuje všechny čtyři typy známky | positive | high | 1 |
| TC-02 | Úspěšný nákup roční známky | positive | high | 1, 2, 6 |
| TC-03 | SPZ s 2 znaky (dolní hranice) je přijata | boundary | medium | 2 |
| TC-04 | SPZ s 1 znakem je odmítnuta | boundary | medium | 2 |
| TC-05 | SPZ s 10 znaky (horní hranice) je přijata | boundary | medium | 2 |
| TC-06 | SPZ s 11 znaky je odmítnuta | boundary | medium | 2 |
| TC-07 | SPZ s diakritikou je odmítnuta | negative | medium | 2 |
| TC-08 | Mezery a pomlčky se odstraní, písmena se převedou na velká | positive | medium | 3 |
| TC-09 | Rozdílné SPZ v obou polích | negative | high | 4 |
| TC-10 | Začátek platnosti za 30 dní je povolen | boundary | medium | 5 |
| TC-11 | Začátek platnosti za 31 dní je odmítnut | boundary | medium | 5 |
| TC-12 | Začátek platnosti včera je odmítnut | negative | medium | 5 |
| TC-13 | SPZ s pokusem o HTML injekci | security | low | 2 |

## TC-01: Nabídka obsahuje všechny čtyři typy známky

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Otevři výběr typu známky.

**Expected result:** Jsou nabídnuty právě 4 typy: 1denní, 10denní, 30denní a roční.

## TC-02: Úspěšný nákup roční známky

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Vyber roční známku.
2. Zadej SPZ 1AB2345 do obou polí.
3. Jako začátek platnosti zvol dnešní datum.
4. Pokračuj na souhrn.

**Expected result:** Souhrn zobrazí SPZ 1AB2345, roční známku, správný začátek a konec platnosti a cenu.

## TC-03: SPZ s 2 znaky (dolní hranice) je přijata

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Zadej SPZ AB do obou polí.
2. Pokračuj.

**Expected result:** Formulář SPZ přijme a pustí zákazníka dál.

## TC-04: SPZ s 1 znakem je odmítnuta

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Zadej SPZ A do obou polí.
2. Pokračuj.

**Expected result:** Zobrazí se chyba o neplatné délce SPZ a zákazník nemůže pokračovat.

## TC-05: SPZ s 10 znaky (horní hranice) je přijata

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Zadej SPZ ABCDE12345 do obou polí.
2. Pokračuj.

**Expected result:** Formulář SPZ přijme.

## TC-06: SPZ s 11 znaky je odmítnuta

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Zadej SPZ ABCDE123456 do obou polí.
2. Pokračuj.

**Expected result:** Zobrazí se chyba o neplatné délce SPZ.

## TC-07: SPZ s diakritikou je odmítnuta

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Zadej SPZ 1ŘB2345 do obou polí.
2. Pokračuj.

**Expected result:** Zobrazí se chyba o nepovolených znacích.

## TC-08: Mezery a pomlčky se odstraní, písmena se převedou na velká

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Do prvního pole zadej '1ab-23 45'.
2. Opusť pole.

**Expected result:** V poli je hodnota 1AB2345.

## TC-09: Rozdílné SPZ v obou polích

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Do prvního pole zadej 1AB2345.
2. Do druhého pole zadej 1AB2346.
3. Pokračuj.

**Expected result:** Zobrazí se chyba o neshodě SPZ a zákazník nemůže pokračovat.

## TC-10: Začátek platnosti za 30 dní je povolen

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Vyber 10denní známku.
2. Jako začátek platnosti zvol datum za 30 dní.

**Expected result:** Datum je přijato.

## TC-11: Začátek platnosti za 31 dní je odmítnut

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Vyber 10denní známku.
2. Jako začátek platnosti zvol datum za 31 dní.

**Expected result:** Datum nelze vybrat nebo se zobrazí chyba.

## TC-12: Začátek platnosti včera je odmítnut

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Vyber 1denní známku.
2. Jako začátek platnosti zvol včerejší datum.

**Expected result:** Datum nelze vybrat nebo se zobrazí chyba.

## TC-13: SPZ s pokusem o HTML injekci

**Preconditions:**
- Zákazník je na stránce nákupu dálniční známky.

**Steps:**
1. Do obou polí zadej <script>alert(1)</script>.
2. Pokračuj.

**Expected result:** Hodnota je odmítnuta jako neplatná a na stránce se nespustí žádný skript.

## Open questions

- Platí stejná pravidla SPZ i pro zahraniční vozidla?
- Jak se počítá konec platnosti 10denní známky, pokud začíná dnes odpoledne?
