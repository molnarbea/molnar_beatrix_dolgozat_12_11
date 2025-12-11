import ertekel
ertekel.ertekeles_bekeres()

import sorozat
sor_lista=sorozat.sorozat()
paratlan=sorozat.paratlan_szamok(sor_lista)
sorozat.konzol_kiir(paratlan)
sorozat.fajlba_kiir(paratlan)

import poggyasz1
borond_lista=poggyasz1.fajl_listaba()
poggyasz1.poggyaszok_szama(borond_lista)
poggyasz1.atlag_tomeg(borond_lista)
poggyasz1.legmagasabb(borond_lista)