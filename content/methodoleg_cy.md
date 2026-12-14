# Sut Mae ScanWait Wales yn Gweithio: Ein Methodoleg

Mae ScanWait Wales yn defnyddio data rhestrau aros diagnostig cyhoeddus gan **StatsWales** (a luniwyd gan Iechyd a Gofal Digidol Cymru o gofnodion byrddau iechyd) i ddangos amseroedd aros arferol, symudiadau yn y ciw, a thueddiadau tymor byr i ganolig ar draws ysbytai a mathau o sganiau GIG Cymru. Gan fod y data swyddogol yn cael ei gyhoeddi fel cipluniau misol wedi'u grwpio i fandiau aros wythnosol yn hytrach nag apwyntiadau cleifion unigol byw, rydym yn cyfuno cyfrif ciw syml â dulliau rhestrau aros a chyfresi amser sefydledig, ynghyd â mesurau diogelu ymarferol pan fo niferoedd yn fach neu pan fo bylchau adrodd yn y data.

---

## 1. Sut Rydym yn Cyfrifo'r Amser Aros Arferol

Er mwyn dod o hyd i'r amser aros arferol (canolrif) ar gyfer sgan penodol yn eich ysbyty dewisol, rydym yn gwneud y canlynol:

- Rydym yn adio'r holl gleifion sy'n aros ar hyn o bryd am y sgan penodol hwnnw i gael cyfanswm maint y rhestr.
- Rydym yn dod o hyd i'r union bwynt hanner ffordd (50%) yn y ciw cleifion hwnnw.
- Rydym yn cyfrif i fyny drwy'r bandiau aros wythnosol nes i ni basio'r pwynt hanner ffordd hwnnw.
- Er mwyn rhoi amcangyfrif diogel a cheidwadol i chi, rydym yn adrodd pen uchaf y band wythnosol hwnnw.
- Os yw'r pwynt hanner ffordd yn glanio yn y band uchaf (40 wythnos a throsodd), rydym yn ei adrodd yn syml fel 40 wythnos.

Cyfeirir at y dull hwn fel Dosbarthiad Amlder Cronnus (Cumulative Frequency Distribution). Mae'n ffordd syml a chadarn o amcangyfrif amseroedd aros ac fe'i defnyddir yn gyffredin ym maes gofal iechyd. Mae ei gyfyngiadau yn gorwedd yn y ffaith ei fod yn seiliedig ar dueddiadau presennol yn hytrach na rhagfynegiadau ar gyfer y dyfodol.

* **Dolen gyfeirio (Dosbarthiad Amlder Cronnus mewn amseroedd aros gofal iechyd):** [NIHR Health Services and Delivery Research, Cumulative frequency distribution in healthcare/NHS analysis](https://www.journalslibrary.nihr.ac.uk/hsdr/HSDR07010)

---

## 2. Sut Rydym yn Cyfrifo Amseroedd Aros Rhagweledig a Thueddiadau Ciw

Er mwyn amcangyfrif i ba gyfeiriad y gallai amseroedd aros a chiwiau symud nesaf yn hytrach na dangos y ciplun diweddaraf yn unig, rydym yn gwneud y canlynol:

- Rydym yn trin pob band aros wythnosol (o 0–1 wythnos hyd at 40+ wythnos) fel bwced sy'n dal cleifion, ac yn cymharu cipluniau misol lle mae cleifion yn symud ymlaen tua phedair wythnos y mis.
- Rydym yn gwirio faint o gleifion sy'n aros yn y ciw o un mis i'r nesaf o'i gymharu â faint sy'n gadael (drwy sganiau wedi'u cwblhau neu dynnu oddi ar y rhestr) i gael cyfradd cadw a chyfradd clirio/all-lif.
- Pan fo gan giw ddigon o gleifion (o leiaf 30 yn aros), rydym yn defnyddio cyfraddau cadw diweddar ar draws bandiau wythnosol i ragamcanu bwcedi cleifion y mis nesaf, yna rydym yn dod o hyd i'r pwynt hanner ffordd 50% newydd (canolrif) ac yn adrodd pen uchaf y band hwnnw (wedi'i gapio ar 40 wythnos).
- Pan fo ciw yn llai (llai na 30 yn aros), gall newidiadau bach yn nifer y cleifion achosi siglenni mawr, felly rydym yn troi at gyfartaledd symudol wedi'i bwysoli ynghyd â newidiadau aros misol diweddar yn lle hynny.
- Rydym yn cymharu'r amser aros rhagweledig â'r amser aros arferol presennol i labelu tuedd y ciw fel un sy'n gostwng, yn sefydlog, neu'n codi, ac rydym hefyd yn ystyried patrymau mis y calendr (gyda llyfnhau a therfynau) wrth ragamcanu ar draws 1 i 6 mis.

Mae'r dull hwn yn defnyddio olrhain ciw stoc-a-llif (adrannol) ochr yn ochr â thymhoroldeb calendr a mesurau diogelu ciwiau bach. Mae ei gyfyngiadau yn gorwedd mewn dibynnu ar gipluniau misol y gorffennol a phatrymau presennol yn hytrach na rhagfynegi newidiadau gweithredol sydyn fel sganwyr allan o waith, clinigau ychwanegol, neu ymchwyddiadau sydyn mewn atgyfeiriadau. Yn ogystal, mae gan ein methodolegau rhagfynegi ddata cymharol brin i weithio gydag ef oherwydd bod y gyfres ddata gyhoeddedig yn weddol newydd, gyda'r pwynt data cynharaf ym mis Awst 2024 a'r cyhoeddiad cyntaf ym mis Hydref 2025. Dylech drin ein rhagfynegiadau presennol fel canllaw cyffredinol yn hytrach na chanlyniad gwarantedig.

* **Dolenni gyfeirio (Modelu rhestrau aros a llif cleifion adrannol / stoc-a-llif):** [Wood & Worthington (2025), Health Care Management Science (drwy PubMed)](https://pubmed.ncbi.nlm.nih.gov/40358652/) a [Mohiuddin et al. (2017), BMJ Open](https://doi.org/10.1136/bmjopen-2016-015007)
* **Dolen gyfeirio (Dadelfennu tymhorol lluosol):** [Hyndman & Athanasopoulos, Forecasting: Principles and Practice, Time Series Decomposition](https://otexts.com/fpp3/decomposition.html)
* **Dolen gyfeirio (Crebachu Bayes Empirig ar gyfer cyfraddau iechyd samplau bach/swnllyd):** [Zhao, Lee, & Barnes (2010), International Journal of Environmental Research and Public Health](https://doi.org/10.3390/ijerph7020380)

---

## 3. Sut Rydym yn Gwirio Rhestrau Ysbytai a Sganwyr

Er mwyn sicrhau mai dim ond gwasanaethau sganio wedi'u cadarnhau y mae defnyddwyr yn eu gweld yn hytrach na labeli gweinyddol neu fapio offer nad yw'n bodoli ar y safle, rydym yn gwneud y canlynol:

- Rydym yn cyflwyno ceisiadau Rhyddid Gwybodaeth (FOI) i bob bwrdd iechyd yng Nghymru oherwydd nad oes set ddata genedlaethol unedig o argaeledd sganwyr gweithredol yn bodoli yng Nghymru.
- Rydym yn croeswirio cofnodion rhestrau aros ar lefel safle yn erbyn yr ymatebion FOI wedi'u gwirio hynny i gadarnhau pa fathau o sganiau sy'n cael eu darparu mewn gwirionedd ym mhob ysbyty.
- Rydym yn hidlo allan grwpiau gweinyddol nad ydynt yn rhai ffisegol a chyfuniadau ysbyty-a-sgan heb eu cadarnhau cyn cyhoeddi unrhyw amseroedd aros presennol na rhagolygon.

Mae'r broses fanwl hon yn sicrhau bod pob ysbyty a sgan a ddangosir ar ScanWait Wales yn adlewyrchu offer go iawn ar y safle. Mae ei chyfyngiadau yn gorwedd mewn dibynnu ar ymatebion FOI cyfnodol, sy'n golygu y gall sganwyr sydd newydd eu gosod neu eu hadleoli dros dro gymryd amser i ymddangos tan y cylch gwirio nesaf.