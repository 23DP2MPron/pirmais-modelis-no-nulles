# Rezultātu interpretācija

## Dati un to avots

Izmantoju UCI Machine Learning Repository datu kopas Adult failu `adult.data`. Tajā ir 1994. gada ASV tautas skaitīšanas datu izlase, un mērķis ir klasificēt, vai gada ienākumu kategorija ir virs 50 000 ASV dolāru. Avots, lejupielādes datums un CC BY 4.0 licence ir norādīti `dati/AVOTS.txt`.

## Tīrīšana

Oriģinālajā failā bija 32 562 CSV ieraksta rindas, no kurām viena bija tukša faila noslēguma rinda. Pēc tīrīšanas palika 32 537 datu rindas. Izmetu 1 tukšu rindu un 24 pilnīgus dublikātus; 0 rindu tika izmestas nepareiza lauku skaita dēļ. Dublikātiem ir pilnīgi vienādas pazīmes un mērķis, taču tie var būt dažādi cilvēki ar vienādām atbildēm; to izmešana var nejauši izņemt īstus cilvēkus. Trūkstošās vērtības trijās kategoriju kolonnās (`workclass`, `occupation`, `native_country`) bija apzīmētas ar `?`; kopā tie bija 4 262 lauki, kas atradās 2 399 rindās. Tos aizstāju ar kategoriju `Nezināms`, nevis izmetu šīs rindas, jo tā būtu zaudēti ap 2 400 novērojumu un pati trūkuma atzīme var nest informāciju par datu ievākšanu. Apgriezu arī liekās atstarpes un pievienoju kolonnu nosaukumus, jo avota failā galvenes nebija.

## Modelis un rezultāti

Random Forest modelis prognozē `income` kategoriju (`<=50K` vai `>50K`). Datus sadalīju stratificēti: 80% apmācībai un 20% testam; nejaušā sadalījuma sākumvērtība ir 42. Testa precizitāte bija **80,9%**, bet bāzes līnija, kas katram piemēram paredz biežāko treniņa klasi `<=50K`, bija **75,9%**. Modelis šo bāzes līniju pārsniedza par **5,0 procentpunktiem**. Salīdzinājums pēc precizitātes viens pats ir nepilnīgs, jo modelī lietotais `class_weight="balanced"` palielina retākās `>50K` klases svaru un var uzlabot tās atrašanu uz kopējās precizitātes rēķina. Testā `>50K` pilnība bija **88,4%**, bet precizitāte **56,7%**: modelis atrod lielu daļu šīs klases piemēru, taču daļa tā pozitīvo prognožu ir kļūdainas. Tātad tas var būt noderīgāks, ja mērķis ir nepalaist garām `>50K` gadījumus, un mazāk piemērots, ja svarīgi izvairīties no kļūdainiem pozitīviem lēmumiem. Bez atkārtotiem mērījumiem vai statistiskas pārbaudes nevar secināt, ka rādītāji noteikti atkārtosies citos datos.

Pēc Random Forest pazīmju nozīmīguma divas svarīgākās kolonnas bija `marital_status` (0,2302) un `relationship` (0,1913). Tas ir ticami: `>50K` īpatsvars `Married-civ-spouse` grupā bija 44,7%, `Husband` grupā 44,9%, bet visā tīrajā datu kopā 24,1%. Vienlaikus šīs pazīmes ir cieši saistītas cita ar citu, un nozīmīgums parāda modeļa izmantoto sakarību, nevis cēloni.

## Viena kļūda

Viens kļūdains testa piemērs bija tīrā CSV datu rindas indekss **3400** (indekss sākas no nulles). Tās pazīmes bija: vecums 39, izglītība `Some-college`, ģimenes stāvoklis `Married-civ-spouse`, attiecības `Husband`, nodarbinātības veids `Self-emp-not-inc` (pašnodarbinātais bez inkorporēta uzņēmuma), profesija `Craft-repair`, 40 darba stundas nedēļā, bez norādītiem kapitāla ienākumiem vai zaudējumiem. Patiesā klase bija `<=50K`, bet modelis paredzēja `>50K`. Iespējams, kļūdu veicināja tas, ka tieši `marital_status` un `relationship` bija divas svarīgākās kolonnas, un `Married-civ-spouse`/`Husband` grupās `>50K` īpatsvars izlasē ir lielāks nekā vidēji; pašnodarbinātības kategorija varēja pievienot vēl vienu šādu signālu. Modelis šo grupu sakarību attiecināja uz konkrēto gadījumu, lai gan cilvēka faktiskie ienākumi bija zem sliekšņa.

## Ierobežojumi

Ar šo modeli **nedrīkst izlemt, vai piešķirt konkrētam cilvēkam aizdevumu**. Dati ir vēsturiski un no ASV, atspoguļo tā laika sabiedrības apstākļus un satur demogrāfiskas pazīmes; testa precizitāte nav pierādījums taisnīgumam, aktuālumam vai piemērotībai finanšu lēmumiem. Modelis ir mācību piemērs, un korelācija starp pazīmi un ienākumu nav cēloņsakarība.

## Pašvērtējums

Man izdevās sakārtot Adult failu, saglabājot trūkstošo vērtību rindas, un apmācīt modeli, kura testa precizitāte bija par 5 procentpunktiem augstāka nekā bāzes līnijai. Man vēl jāiemācās labāk izvērtēt, kā `class_weight="balanced"` ietekmē kļūdainās prognozes, jo `>50K` pilnība bija augsta, bet precizitāte krietni zemāka. Nākamreiz salīdzinātu šo modeli ar tādu pašu Random Forest bez `class_weight` un salīdzinātu abu modeļu precizitāti, pilnību un kļūdu piemērus.
