import random

def sorozat():
    print("2/A,B,C")
    sor_lista=[]
    while len(sor_lista)<12:
        szam=random.randint(-10,1000)
        sor_lista.append(szam)
    sor=""
    i=0
    while len(sor_lista)>i:
        sor+=str(sor_lista[i])
        if i!=len(sor_lista)-1:
            sor+="$"
        i+=1
    print(f"\t{sor}")
    return sor_lista

def paratlan_szamok(lista):
    i=0
    paratlan=0
    while len(lista)>i:
        if lista[i]%2!=0:
            paratlan+=1
        i+=1
    return paratlan

def konzol_kiir(paratlan):
    print("2/D,E")
    print(f"\tA páratlanok száma: {paratlan}.")

def fajlba_kiir(paratlan):
    f=open("eredmeny.txt","w",encoding="UTF-8")
    f.writelines("2/F\n")
    f.writelines(f"\tA páratlanok száma: {paratlan}")
    f.close()