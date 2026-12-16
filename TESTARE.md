# Checklist de acceptanță — MindDirect v1.0

Testele manuale de mai jos sunt **neexecutate** la livrare și trebuie rulate după deployment pe iPhone (Safari și Add to Home Screen). Testele de logică Node au trecut. Testul automat de browser este inclus, dar a fost blocat de politica browserului din mediul de execuție.

| # | Verificare | Rezultat așteptat |
|---|---|---|
| 1 | Lansare în portret, Safari și Home Screen | Header 2×2, opt etichete, „…”; fără scroll sau text tăiat |
| 2 | Swipe stânga 20/55/100 px | Portocaliu / portocaliu închis / roșu; valori −1/−2/−3 |
| 3 | Swipe dreapta 20/55/100 px | Verde deschis / mediu / închis; valori +1/+2/+3 |
| 4 | În timpul gestului, redu distanța și inversează sensul | Culoare actualizată; rândul nu se mișcă |
| 5 | Revino la origine, tap simplu, gest vertical, întrerupe gestul | Nicio salvare și nicio avansare |
| 6 | Patru swipe-uri valide | S → P → E → R → History, o singură experiență |
| 7 | Alege altă componentă în header, corectează | Valoare înlocuită; avans către următoarea lipsă |
| 8 | Închide aplicația după două gesturi; redeschide | Sesiunea parțială se reia |
| 9 | Meniu History sau Data în timpul captării | Experiență parțială, același ID; captarea goală nu se înregistrează |
| 10 | Continuă/Corectează SPER din History | ID păstrat; fără duplicare |
| 11 | Adaugă, editează și anulează reflecția | Textul persistă; anularea nu suprascrie |
| 12 | Export CSV/JSON; inspectează în Files/Excel | Valori, intensități, statusuri și reflecție corecte |
| 13 | Reimportă backupul; apoi backup cu același ID și text modificat | Duplicate ignorate, conflict raportat; date locale păstrate |
| 14 | Import JSON invalid (ex. intensitate 4) | Refuz înainte de modificare |
| 15 | După prima încărcare completă, activează modul Avion | Lansare, captare, History și reflecție funcționale offline |
| 16 | Publică o versiune cu cache nou, redeschide PWA | Datele vechi rămân intacte |
| 17 | Verifică gesturile aproape de margini și cu o singură mână | Fără activări accidentale ale navigării Safari; calibrează pragurile dacă e necesar |
| 18 | Mod întunecat și ecran mai mic | Contrast suficient; toate etichetele vizibile |
