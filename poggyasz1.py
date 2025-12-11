from Borond import Borond
def fajl_listaba():
    f=open("csomag.txt","r",encoding="UTF-8")
    f.readline()
    sor=f.readlines()
    f.close()
    
    borondok=[]
    for i in range (len(sor)):
        adat=sor[i].strip().split("#")
        borond=Borond(adat[0],adat[1],adat[2],adat[3])
        borondok.append(borond)
    return borondok

def poggyaszok_szama(lista):
    print("3/A,B")
    print(f"\tA poggyászok száma: {len(lista)}.")

def atlag_tomeg(lista):
    print("3/C")
    kilo=0
    borond_51=0
    for i in range(len(lista)):
        if lista[i].szelesseg==51:
            borond_51+=1
            kilo+=lista[i].tomeg
    gramm=kilo*1000
    atlag=gramm/borond_51
    print(f"\tAz 51 cm-es poggyászok átlag tömeg értéke: {atlag:.0f}g")

def legmagasabb(lista):
    print("3/D")
    magas=0
    magas_i=0
    for i in range(len(lista)):
        if lista[i].magassag>magas:
            magas=lista[i].magassag
            magas_i=lista[i]
    print(f"\tA legmagasabb poggyász méretei: {magas_i.szelesseg}x{magas_i.magassag}x{magas_i.melyseg}, tömege: {magas_i.tomeg}kg.")