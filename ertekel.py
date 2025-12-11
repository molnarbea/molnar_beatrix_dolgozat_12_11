def ertekeles_bekeres():
    print("1/A,B")
    etel=input("\tÉtel neve: ")
    rendelo=input("\tÉtel rendelőjének neve: ")
    ertekeles=int(input("\tÉrtékelés (1-5): "))
    eredmeny=""
    if ertekeles<=0:
        eredmeny="Az értékelés nem lehet negatív!"
    elif ertekeles>5:
        eredmeny="5 pont feletti értékelés nem elfogadható!"
    else:
        eredmeny="Köszönjük az értékelést!"
    print("1/C")
    print(f"\t{eredmeny}")
