# Budžeta plānotājs

## Programmas nosaukums
Budžeta plānotājs

## Mērķis
Programma palīdz lietotājam pārlūkā ievadīt ienākumus un izdevumus, apskatīt visus ierakstus, aprēķināt bilanci un saglabāt datus CSV failā.

## Kā lietot programmu
1. Instalē Flask, ja tas vēl nav uzstādīts: `pip install flask`
2. Palaid programmu ar komandu: `python app.py`
3. Atver pārlūkā adresi `http://127.0.0.1:5000`
4. Aizpildi formu, lai pievienotu ienākumu vai izdevumu.
5. Izmanto filtrus, lai atlasītu ierakstus pēc tipa vai datuma.
6. Atver `/bilance`, lai redzētu kopsavilkumu.

## Galvenās iespējas
- Pievienot ienākumu
- Pievienot izdevumu
- Aprēķināt bilanci
- Saglabāt datus CSV failā
- Ielādēt datus pēc programmas atkārtotas palaišanas
- Dzēst ierakstus
- Filtrēt pēc tipa un datuma
- Validēt ievadītos datus

## Koda apraksts
- `ieladet_datus()` nolasa datus no `dati.csv`.
- `saglabat_datus()` saglabā visus ierakstus CSV failā.
- `kopsavilkums()` aprēķina ienākumus, izdevumus un bilanci.
- `index()` parāda sākumlapu ar formu, filtriem un ierakstu tabulu.
- `pievienot()` pārbauda ievadi un pievieno jaunu ierakstu.
- `dzest()` izdzēš izvēlēto ierakstu.
- `bilance_lapa()` parāda atsevišķu bilances lapu.

## Ekrānattēli
Šeit vari ielikt ekrānattēlus no:
- sākumlapas
- bilances lapas
- filtrēšanas piemēra

## Secinājumi
Šajā projektā izmantots Flask, HTML, CSS un CSV datu glabāšana. Programma parāda, kā ar Python var izveidot vienkāršu, bet praktisku tīmekļa lietotni budžeta plānošanai.
