# Hakuagentti

Sivu: https://verkomponist.github.io/hakuagentti/

Ennen jokaista hakua lue ja noudata tiedostoa `HAKUOHJE.md`.

Ajastetut tehtävät päivittävät vain tiedoston `data.json` ja ajavat sen jälkeen `python3 build_ics.py` ennen committia (luo kansion `ics/` kalenteritiedostot "Lisää kalenteriin" -napeille). Muoto:

```
{
  "paivitetty": "2026-12-21T12:55",            // Berliinin aikaa
  "jatkuvat_naytetty": ["id", ...],             // Top 5:ssä jo näytetyt jatkuvan haun kohteet
  "lists": {
    "top5" | "residenssit" | "professuurit" | "kilpailut": [
      {
        "id": "pysyva-tunniste",                 // sama id joka päivityksessä
        "nimi": "Kohteen nimi",
        "deadline": "2027-01-15T23:59",          // Berliinin aikaa, pelkkä päivä, tai null jatkuvalle haulle
        "kiire": true,                           // listan kiireikkunan sisällä
        "mennyt": false,
        "uusi": true,                            // löydetty tällä viikolla
        "merkinta": "Tärkeä" | "Tarpeeton" | "Tehty" | "", // Miikan merkintä, älä muuta
        "merkitty": "YYYY-MM-DD",   // päivä, jolloin Tehty/Tarpeeton merkittiin (Tilastot-kaavio); aseta kun Miika pyytää merkinnän, älä muuta muuten
        "kalenterissa": false,                   // Miikan tieto, älä muuta
        "linkki": "https://virallinen.hakusivu",
        "tiedot": [["Maa ja kaupunki", "Berliini, Saksa"], ["Raha", "1 500 €/kk"]]
      }
    ]
  }
}
```

## Sivulta lähetetyt merkinnät

Tilastot-välilehden nappi ”Lähetä merkinnät Claudelle” avaa GitHub-issuen (label `merkinnat`), jossa on JSON-lohko: `[{id, merkinta, merkitty?, kalenterissa?}]`. Kirjaa ne näin:

1. `python3 apply_marks.py` – kirjaa avoimet merkintäissuet data.json-tiedostoon ja tulostaa issuenumerot.
2. `python3 build_ics.py`, commit ja push.
3. `python3 apply_marks.py --close <numerot>` – kommentoi ja sulkee issuet.

Ensimmäinen maanantaiajo (Residenssit ja apurahat) tekee tämän aina ennen hakua. Miikan merkintöjä ei muuteta muuten.
