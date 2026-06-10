# Scripts for å sende ut Nettskjema-kursevaluering til hele IFI

- Henter en liste med alle IFI-emner fra Vortex/nettsidene til UiO
  - Sorterer de mellom bachelor/master, så master-emnene kan få engelsk skjema
- Genererer et "script" man paster i konsollen inne på Nettskjema. Det scriptet
  vil for hvert emne:
  - Opprette skjema fra mal som ligger _i_ scriptet
  - Sende ut invitasjoner til alle studentene, til en spesifisert tid

## Brukerguide

0. Gå på [IFI](https://ifi.uio.no), vær i [FUI](https://ififui.no), og ha
   tilgang til [emneevalueringsfunksjonaliteten til
   Nettskjema](https://www.uio.no/for-ansatte/arbeidsstotte/sta/kvalitetssystem/emneevaluering/emneevaluering-i-nettskjema.html).
1. Åpne [main.py](./main.py) i din editor of choice
   - Tilpass `BLAKCLISTED_COURSES` utifra hva som måtte ligge på Vortex, som du
     ikke ønsker å sende ut KE for
   - Sett hardkodet semester øverst i filen. Du skriver det semesteret du vil
     sende KE for, ikke det semesteret som nødvendigvis er nå.
2. Kjør `$ python main.py`. Dette vil hente alle emnene, og skrive de til
   [courses.js](./courses.js), sortert. Du vil måtte innstallere
   [BeautifulSoup](https://pypi.org/project/beautifulsoup4/) hvis du ikke har
   det fra før, `$ pip install beautifulsoup4`. Dette er en pakke som brukes for
   å ekstrahere info fra nettsidene til UiO.
   - En liste med `{ code: 'IN5700', name: 'Tåke og Sky Databehandling', level: 'master',
semester: 'h25' },`, for alle emner
   - [course_codes.py](./course_codes.py) er en ressursfil, som gjør det
     faktiske arbeidet. Den kjøres aldri direkte. Der kan man også endre
     IFI-spesifikke ting for å bruke dette opplegget et annet sted på UiO.
3. Tilpass [console.js](./console.js) utifra din kontekst. **NB**: Alle
   endringer må gjøres både for `console.js` **og**
   [console-ENGELSK.js](./console-ENGELSK.js) (fortrinnsvis med forskjellige emner).
   - Lim inn kursene fra forrige steg nederst i filen.
   - Sett verdi på `INVITE_TIMESTAMP`-konstanten. Invitasjonene vil scheduleres
     til dette tidspunktet.
   - Endre `commonHeaders` til å være dine faktiske Nettskjema-headers
     - Litt usikker på hvor nødvendig dette er, kanskje det ikke trengs :shrug:
   - Legg inn riktig semester (1) i `payload` og (2) der tittelen på det nye skjemaet
     blir satt.
4. Gå til [nettskjema.no](https://nettskjema.no), og paste `console.js` i
   konsollen. **Dette vil sende ut invitasjoner til samtlige emner**.
   - Samme for den engelske versjonen, hvis relevant.
5. Profit

## Hvilket skjema som blir brukt // Redigere skjemaet

Alle Nettskjema™-skjemaer, er JSON. Du vil få tak i relevant JSON, og legge den
øverst i [console.js](./console.js).
Den greieste måten å få tak i JSON, er å bygge et skjema på Nettskjema, og
_kopiere det_, når det er ferdigbygget. Når du kopierer det, vil det gå ut en
request, som har den JSONen du er ute etter som payload. Finn requesten i
nettverksfanen, og kopier payloaden.

Denne JSONen inneholder både info om skjemaets innhold og innstillinger, og
dermed ogå hvilke brukere/API-klienter som har tilgang til det. Du ønsker
naturligvis at riktige folk skal ha tilgang til skjemaet ditt. Dette sikrer dét.
**NB**: Hvis du kjører scriptet sånn det ligger nå uten å endre på
skjema-definisjonen, vil _jeg_ få tilgang til skjemaet ditt :smiling_imp:

Husk å se over både (1) skjema-_innhold_, og (2) skjema-innstillinger. Viktig.

## Disclaimer

Dette er basically hackathon-kode laget for å slukke branner. Det gjorde jobben H25 OG V26(!),
men det er ikke vakkert :)

All bruk på eget ansvar.

---

oliverrj@fui, januar 2026.
