> **Huom. 25.12.2026 alkaen** hakuagentin tiedot ja merkinnät ovat Claude-sovelluksessa (artifakti 135f14e4-d6bc-44ff-8d93-05413c6fc973, tietokanta: lists/*, marks/*, meta/info). Tämän repositorion data.json ja GitHub-sivu eivät enää päivity; HAKUOHJE.md on edelleen hakujen ohje.

# Hakuagentti

Sivu: https://verkomponist.github.io/hakuagentti/

Ennen jokaista hakua lue ja noudata tiedostoa `HAKUOHJE.md`.

Ajastetut tehtävät päivittävät vain tiedoston `data.json` ja ajavat sen jälkeen `python3 build_ics.py` ennen committia (luo kansion `ics/` kalenteritiedostot "Lisää kalenteriin" -napeille). Muoto:

```
{
  "paivitetty": "2026-12-21T12:55",            // Berliinin aikaa
  "jatkuvat_naytetty": ["id", ...],             // Top 7:ssä jo näytetyt jatkuvan haun kohteet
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
        "merkitty": "YYYY-MM-DD",   "muutettu": "ISO-aika",   // päivä, jolloin Tehty/Tarpeeton merkittiin (Tilastot-kaavio); aseta kun Miika pyytää merkinnän, älä muuta muuten
        "kalenterissa": false,                   // Miikan tieto, älä muuta
        "linkki": "https://virallinen.hakusivu",
        "tiedot": [["Maa ja kaupunki", "Berliini, Saksa"], ["Raha", "1 500 €/kk"]]
      }
    ]
  }
}
```

## Sivulta lähetetyt merkinnät

Sivu lähettää jokaisen merkinnän (Tärkeä, Tehty, Tarpeeton, Kalenterissa) automaattisesti GitHub-issueksi (label `merkinnat`), kun laitteelle on asetettu avain (Tilastot → Synkronointi). Issuen JSON-lohko: `[{id, merkinta?, merkitty?, kalenterissa?, aika}]`, `aika` = ISO-aikaleima. Sivu lukee avoimet merkintäissuet aina välilehteä vaihdettaessa, joten laitteet synkronoituvat heti. Viimeisin `aika` voittaa.

Kirjaa issuet pysyvästi data.json-tiedostoon (kenttä `muutettu` = viimeisimmän kirjatun merkinnän aika):

1. `python3 apply_marks.py` – kirjaa avoimet merkintäissuet ja tulostaa issuenumerot.
2. `python3 build_ics.py`, commit ja push.
3. `python3 apply_marks.py --close <numerot>` – kommentoi ja sulkee issuet (vasta pushin jälkeen).

Ensimmäinen maanantaiajo (Residenssit ja apurahat) tekee tämän aina ennen hakua. Miikan merkintöjä ei muuteta muuten.

## Konferenssit (testivaihe)

`lists.konferenssit`: konferenssit ja julkaisujen call for papers -haut. deadline = abstraktin/artikkelin jättöpäivä, kiireikkuna 14 päivää. Lisäkenttä `pisteet` (0–10): aihe (laulajan ja säveltäjän kommunikaatio, vokaalisävellys, notaatio/graafinen notaatio, tekoäly musiikissa, (kokeellinen) musiikkiteatteri, ooppera), sijainti (Pohjoismaat ja Keski-Eurooppa eniten) ja koko/arvostus. Perustelu tiedot-kentässä ["Pisteet", "7/10 – ..."]. Sivu näyttää alle 5 pisteen kohteet kokoontaitettuina. Miika kuratoi merkinnöillä (Tärkeä = osuma, Tarpeeton = ohilyönti); pisteytystä tarkennetaan niiden perusteella ennen kuin haku lisätään maanantain ajoihin.

## Menestyneet hakemukset ja haku
- Tehdyiksi merkityissä korteissa on ruutu **Menestyi**. Merkintä kulkee samaa issue-reittiä (`{"id", "menestyi": true/false, "menestyi_pvm", "aika"}`); `apply_marks.py` kirjaa kentät `menestyi`, `menestyi_pvm` ja `menestyi_aika` data.json-tiedostoon.
- Tilastoissa menestyneet näkyvät kertymäkaavion kultaisena viivana, omana lukunaan ja osuutena tehdyistä.
- Yläreunan hakukenttä etsii sanoja kaikista listoista (nimi, tiedot, linkki).
