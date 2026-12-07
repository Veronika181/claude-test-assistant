Feature: Nákup elektronické dálniční známky

  @TC-01 @positive @high
  Scenario: Nabídka obsahuje všechny čtyři typy známky
    Given Zákazník je na stránce nákupu dálniční známky.
    When Otevři výběr typu známky.
    Then Jsou nabídnuty právě 4 typy: 1denní, 10denní, 30denní a roční.

  @TC-02 @positive @high
  Scenario: Úspěšný nákup roční známky
    Given Zákazník je na stránce nákupu dálniční známky.
    When Vyber roční známku.
    And Zadej SPZ 1AB2345 do obou polí.
    And Jako začátek platnosti zvol dnešní datum.
    And Pokračuj na souhrn.
    Then Souhrn zobrazí SPZ 1AB2345, roční známku, správný začátek a konec platnosti a cenu.

  @TC-03 @boundary @medium
  Scenario: SPZ s 2 znaky (dolní hranice) je přijata
    Given Zákazník je na stránce nákupu dálniční známky.
    When Zadej SPZ AB do obou polí.
    And Pokračuj.
    Then Formulář SPZ přijme a pustí zákazníka dál.

  @TC-04 @boundary @medium
  Scenario: SPZ s 1 znakem je odmítnuta
    Given Zákazník je na stránce nákupu dálniční známky.
    When Zadej SPZ A do obou polí.
    And Pokračuj.
    Then Zobrazí se chyba o neplatné délce SPZ a zákazník nemůže pokračovat.

  @TC-05 @boundary @medium
  Scenario: SPZ s 10 znaky (horní hranice) je přijata
    Given Zákazník je na stránce nákupu dálniční známky.
    When Zadej SPZ ABCDE12345 do obou polí.
    And Pokračuj.
    Then Formulář SPZ přijme.

  @TC-06 @boundary @medium
  Scenario: SPZ s 11 znaky je odmítnuta
    Given Zákazník je na stránce nákupu dálniční známky.
    When Zadej SPZ ABCDE123456 do obou polí.
    And Pokračuj.
    Then Zobrazí se chyba o neplatné délce SPZ.

  @TC-07 @negative @medium
  Scenario: SPZ s diakritikou je odmítnuta
    Given Zákazník je na stránce nákupu dálniční známky.
    When Zadej SPZ 1ŘB2345 do obou polí.
    And Pokračuj.
    Then Zobrazí se chyba o nepovolených znacích.

  @TC-08 @positive @medium
  Scenario: Mezery a pomlčky se odstraní, písmena se převedou na velká
    Given Zákazník je na stránce nákupu dálniční známky.
    When Do prvního pole zadej '1ab-23 45'.
    And Opusť pole.
    Then V poli je hodnota 1AB2345.

  @TC-09 @negative @high
  Scenario: Rozdílné SPZ v obou polích
    Given Zákazník je na stránce nákupu dálniční známky.
    When Do prvního pole zadej 1AB2345.
    And Do druhého pole zadej 1AB2346.
    And Pokračuj.
    Then Zobrazí se chyba o neshodě SPZ a zákazník nemůže pokračovat.

  @TC-10 @boundary @medium
  Scenario: Začátek platnosti za 30 dní je povolen
    Given Zákazník je na stránce nákupu dálniční známky.
    When Vyber 10denní známku.
    And Jako začátek platnosti zvol datum za 30 dní.
    Then Datum je přijato.

  @TC-11 @boundary @medium
  Scenario: Začátek platnosti za 31 dní je odmítnut
    Given Zákazník je na stránce nákupu dálniční známky.
    When Vyber 10denní známku.
    And Jako začátek platnosti zvol datum za 31 dní.
    Then Datum nelze vybrat nebo se zobrazí chyba.

  @TC-12 @negative @medium
  Scenario: Začátek platnosti včera je odmítnut
    Given Zákazník je na stránce nákupu dálniční známky.
    When Vyber 1denní známku.
    And Jako začátek platnosti zvol včerejší datum.
    Then Datum nelze vybrat nebo se zobrazí chyba.

  @TC-13 @security @low
  Scenario: SPZ s pokusem o HTML injekci
    Given Zákazník je na stránce nákupu dálniční známky.
    When Do obou polí zadej <script>alert(1)</script>.
    And Pokračuj.
    Then Hodnota je odmítnuta jako neplatná a na stránce se nespustí žádný skript.
