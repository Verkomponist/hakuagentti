# Hakuohje (pakollinen kaikille hakuajoille)

Tämä ohje täydentää hakuagentin sääntöjä. Lue se ennen jokaista hakua ja noudata sitä. Testiajo 16.12.2026 löysi alle kymmenesosan siitä, mitä Musen agentti löysi, koska hakuja oli liian vähän ja ne olivat liian yleisiä. Alla olevat kohdat korjaavat sen.

## −1. Ensin: Miikan lähettämät merkinnät (vain ajo 1/5 Residenssit ja apurahat, sekä kun Miika sanoo ”hae merkinnät”)

Ennen hakua aja `python3 apply_marks.py`. Se kirjaa avoimet `merkinnat`-issuet data.json-tiedostoon ja tulostaa issuenumerot. Jos numeroita tuli, aja `python3 build_ics.py`, commitoi ja pushaa, ja aja sitten `python3 apply_marks.py --close <numerot>`. Jos gh api ei toimi, lue issuet osoitteesta https://github.com/Verkomponist/hakuagentti/issues?q=label%3Amerkinnat+is%3Aopen ja kirjaa JSON-lohkon kentät (merkinta, merkitty, kalenterissa) käsin.

## 0. Ensisijaiset lähteet (tarkistetaan joka ajossa)

Nämä kaksi lähdettä käydään läpi ensimmäisinä ja kokonaan, jokaisessa ajossa:

- **composers.fi** (Suomen Säveltäjät): apurahat https://composers.fi/saveltajille/apurahat/ (Sibelius-rahasto, Madetoja-säätiö, matka-avustukset, sävellyskonserttituet), residenssit https://composers.fi/saveltajille/residenssit/, kalenterin kategoriat kilpailut https://composers.fi/tapahtumatyyppi/kilpailut/, teoshaut https://composers.fi/tapahtumatyyppi/teoshaut/ ja residenssihaut https://composers.fi/tapahtumatyyppi/residenssihaut/. Avaa jokainen ilmoitus.
- **TINFO** (tinfo.fi): https://www.tinfo.fi/fi/Apurahavahti, https://www.tinfo.fi/fi/tags/Apurahat ja https://www.tinfo.fi/fi/Avoimia-hakuja. Avaa jokainen ilmoitus. Merkitse erikseen haut, joissa on jatkuva haku (ei deadlinea).

Lisäksi klaavi.fi (Sibelius-rahasto, Musiikintekijöiden rahasto, Teoston kulttuurisäätiö, Madetoja-säätiö) ja musicfinland.fi.

## 0b. Jatkuvan haun kohteet

Haut, joissa on jatkuva haku (ei deadlinea), eivät kuulu Residenssit-, Professuurit- tai Kilpailut-listoille, koska niillä ei ole deadlinea aikaikkunassa. Top 7 -ajo ottaa joka viikko kaksi kohdetta TINFOn Apurahavahdista (https://www.tinfo.fi/fi/Apurahavahti); ne voivat olla jatkuvia hakuja tai hakuja, joilla on takaraja. Mieluiten joka viikko ainakin yksi, jota ei ole ennen näytetty (data.json: jatkuvat_naytetty).

## 1. Aikaikkuna kuukausi kerrallaan

Ikkuna alkaa tästä päivästä ja päättyy 8 viikon päähän. Hae jokaiselle ikkunaan osuvalle kuukaudelle erikseen, myös kuluvalle kuukaudelle (esim. "deadline December 2026", "Bewerbungsschluss Dezember 2026", "hakuaika joulukuu"). Pelkkä "ensi kuu" -haku jättää lähimmät, kiireellisimmät haut löytymättä.

## 2. Kokoojasivut käydään läpi järjestelmällisesti

Kokoojasivuja käytetään löytämiseen (tiedot tarkistetaan aina virallisesta lähteestä). Avaa listaussivut WebFetchillä ja käy ne läpi, älä tyydy hakutuloksen katkelmaan.

Residenssit ja apurahat:
- resartis.org/open-calls ja resartis.org/resartis-open-calls/, transartists.org, on-the-move.org/news, callopen.art (myös /open-calls/medium/soundart), artconnect.com, xhbt.org/open-calls, e-flux.com/announcements, artistcommunities.org/directory/open-calls, kunst-stipendium.de/stipendien/disziplin/musik, ulysses-platform.eu/opportunities, opencall.guru, contemporaryperformance.com/category/opportunities/ (Contemporary Performance Network: avaa ilmoitukset, listalla näkyy vain julkaisupäivä. Suurin osa hauista on tanssille, teatterille ja kuvataiteelle – ota mukaan vain haut, jotka sopivat musiikille, sävellykselle, vokaaliperformanssille (vrt. Voicing Borders) tai taiteelliselle tutkimukselle; tanssi-, teatteri- ja kuvataidehaut vain, jos ne nimenomaan hyväksyvät myös säveltäjiä tai ääni-/musiikkitaiteilijoita)
- Suomi: composers.fi (Suomen Säveltäjät: matka-avustukset, sävellyskonserttituet, Madetoja-säätiö, tapahtumat), artists.fi, taike.fi, skr.fi (myös liikkuvuusapurahat, joita haetaan ympäri vuoden), koneensaatio.fi, kordelin.fi, wihurinrahasto.fi, villakaro.org, Suomen residenssit (Arteles, KUCKU, Kökar, Saari, HIAP)
- Pohjoismaat ja EU: nkk.org (Nordic Culture Point: liikkuvuus- ja verkostotuet), Culture Moves Europe (goethe.de), Creative Europe
- Saksa: initiative-musik.de, musikfonds.de, berlin.de/sen/kultur (antragsfristen), Kulturstiftung des Bundes, osavaltioiden ja kaupunkien portaalit, miz.org, komponist-innenverband.de/ausschreibungen, Kulturakademie Tarabya, Villa Aurora, Auslandsstipendien

Professuurit:
- academicjobs.fandom.com/wiki/Music_Studies_2026-2027 (päivitä vuosi), wissenschaftsstellen.de, akademische-jobs.de, academics.de (Zeit), jobs.ac.uk, jobs.chronicle.com, higheredjobs.com, musicalchairs.info/teaching-jobs, aec-music.eu (vacancies), musikforschung.de/stellenangebote, kupf.at/kulturjobs
- Pohjoismaiset akatemiat suoraan: Uniarts Helsinki, KMH, NMH, Göteborg, Malmö, DKDM, RAMA, Grieg-akademiet, Sibelius-Akatemia
- Saksankieliset Musikhochschulen suoraan (Stellenangebote-sivut)

Kilpailut:
- musicalchairs.info/composer/competitions, composers.fi (tapahtumat, kilpailut), komponist-innenverband.de/ausschreibungen, ulysses-platform.eu, cmccanada.org (opportunities), waldenschool.org (competitions), grantgigs.music (kilpailut: https://www.grantgigs.music/competitions – käy läpi kaikki sivut; ota vain sävellyskilpailut ja call for scores -haut, jätä pois laulunkirjoitus-, esiintyjä- ja ikärajoitetut nuorten/koululaisten haut, joihin Miika ei kelpaa; sivusto ei näytä hakuehtoja ilman tiliä, joten varmista määräaika, maksu, palkinto ja kelpoisuus aina järjestäjän omalta sivulta), newmusicusa.org, composersite.com, prxludes.net/opportunities

## 3. Kielet

Hae vähintään suomeksi, ruotsiksi, saksaksi ja englanniksi. Lisää ranska, espanja/katalaani ja italia kilpailuihin ja residensseihin (esim. "concours de composition 2027", "premio de composición 2027", "concorso di composizione 2027", "appel à candidatures résidence 2027").

## 4. Syvyys

- Tavoite: residenssit ja apurahat vähintään 30 kohdetta, kilpailut vähintään 15, professuurit kaikki löytyvät.
- Jatka hakemista, kunnes kaksi peräkkäistä uutta hakua tai lähdettä ei tuo uusia kohteita.
- Käy kokoojasivuilla seuraavatkin sivut (pagination), älä vain ensimmäistä.

## 5. Mitä otetaan mukaan

- Maksulliset residenssit mukaan; maksu kirjataan Raha-kenttään.
- Pelkkää tilaa tarjoavat residenssit (ei stipendiä) mukaan.
- Yhdysvaltain professuurit kuuluvat Professuurit-listalle (vain Top 7 jättää ne pois).
- Kuoro-, laulu-, puhallin- ja soolokilpailut mukaan; laulunkirjoituskilpailut pois.
- Kilpailuissa sijainnilla ei ole merkitystä: kansainväliset kilpailut mukaan maasta riippumatta (myös USA, Aasia ym.). Tee lisäksi kevyt erillishaku (enintään 2–3 hakua per ajo, ei syvempää kaivamista – näitä on vähän) ooppera- ja musiikkiteatteritilauspalkinnoista (esim. "opera composition prize 2027", "opera commission competition", "composer librettist team call"), myös yliopistojen ja oopperatalojen omilta sivuilta – ne eivät yleensä näy kokoojasivuilla. Esimerkki: Pellicciotti Opera Composition Prize (SUNY Potsdam).
- Rajausehto (asuinpaikka, kansalaisuus, ikä) suljetaan pois vain, jos se selvästi sulkee Miikan ulos. Saksassa asuvaa koskevat rajoitukset (esim. DAAD Artists-in-Berlin, Humboldt) mainitaan.

## 5b. Suomen Saksan-instituutin johto- ja kulttuuripaikat (ajo 2/5 Professuurit, kerran kuukaudessa: kuukauden ensimmäisen maanantain ajossa)
- Miika haluaa tietää heti, jos Suomen Saksan-instituutista (Finnland-Institut in Deutschland, Berliini) haetaan johtajaa, apulaisjohtajaa tai kulttuurista/taideohjelmasta vastaavaa (esim. kulttuurivastaava, ohjelmapäällikkö, Kulturreferent/in, Programmleitung).
- Tarkista kuukauden ensimmäisessä ajossa (myös jos Miika pyytää erikseen): https://finnland-institut.de/ (etusivu ja ajankohtaiset, sekä suomen- että saksankielinen versio) ja haku sivustolta sanoilla "hakee", "johtaja", "Stellenausschreibung", "sucht", "Leitung". Ilmoitukset julkaistaan yleensä PDF:nä (wp-content/uploads), esim. johtajahaku 28.8.2026 kolmivuotiskaudelle 1.2.2027 alkaen (voidaan jatkaa kerran). Paikka voi vapautua myös kesken kauden, joten seurantaa ei jätetä odottamaan kauden loppua.
- Tarkista lisäksi valtiolle.fi, duunitori.fi ja oph.fi hakusanoilla "Saksan-instituutti" / "Finnland-Institut".
- Löytynyt paikka lisätään lists.professuurit-listalle (Kelpoisuus-kenttään "Kulttuuri-instituutti, ei yliopistopaikka"), vaikka se ei täytä yliopistopaikan kriteerejä. Harjoittelupaikat ja hallinto-/taloustehtävät jätetään pois.

## 6. Tarkistus

- Avaa jokaisen kohteen virallinen sivu. Älä kirjoita "ei mainittu" maksusta, palkinnosta tai palkasta lukematta sivua.
- Linkki on virallinen sivu, ei kokoojasivu eikä uudelleenohjauslinkki.
- Älä lisää samaa hakua kahdesti (yhdistä saman haun eri lähteet yhdeksi kohteeksi).

## Konferenssit ja call for papers -haut (lists.konferenssit)

Pisteet 0–10 (alle 5 näytetään kokoontaitettuna). Kuratoitu Miikan merkintöjen perusteella 16.12.2026.

- **Aihe 0–5:** ydinaiheet +5: laulajan ja säveltäjän kommunikaatio, vokaalimusiikin säveltäminen, notaatio ja graafinen notaatio, tekoäly musiikissa, (kokeellinen) musiikkiteatteri, ooppera, laulupedagogiikka (erityisesti klassinen laulu ja nykymusiikki). Yleinen, laajalle yleisölle suunnattu laulun tai musiikin konferenssi (esim. kaikkien laulunopettajien yhdistyksen vuosikokous) enintään +2. Säveltäminen ja taiteellinen tutkimus +3. Performanssitaide / esitystaide +2. Elektroakustinen tai yleinen musiikki +1. Teatteri ilman musiikkia, musiikkikasvatus, musiikkihistoria, kognitio 0.
- **Muoto:** jos tässä vaiheessa riittää abstrakti, +1.
- **Sijainti:** Pohjoismaat ja Keski-Eurooppa +2, muu Eurooppa +1, muualla 0, hyvin kaukana (Australia, Oseania, Etelä-Amerikka) −1 ellei matkarahoitusta tai etäosallistumista. Aihe painaa sijaintia enemmän: hyvä aihe kelpaa kaukanakin.
- **Koko ja arvostus:** 0–2.
- **Matkarahoitus:** järjestäjä tarjoaa matka-apurahoja tai kattaa matkat +1. Kaukaisissa kohteissa (esim. Etelä-Amerikka) ilman matkarahoitusta mainitse se Kelpoisuus-kentässä – abstraktin voi silti lähettää.
- **Miinukset:** opiskelijakonferenssi −2 (väitöskirjatutkijoiden järjestämä mutta kaikille avoin −1), kaupallinen konferenssijärjestäjä −2, julkaisumaksu (APC) −1.
- **TENOR** (International Conference on Technologies for Music Notation and Representation) otetaan aina listalle, kun siitä tulee tietoa (seuraava kutsu, päivät, paikka), pisteet 10. Tarkista joka ajossa tenor-conference.org ja edellisen järjestäjän sivut.
