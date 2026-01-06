from database import Database
from dyremad import Dyremad

db = Database()

def menu():
    while True:
        print("\nPROGRAM FUNKTIONER")
        print("1) Indsæt et nyt produkt")
        print("2) Fjern et produkt fra databasen")
        print("3) Opdater et produkt i databasen")
        print("4) Vis alle produkter")
        print("5) Søg efter produkter via titel")
        print("6) Søg efter et bestemt produkt via ID")
        print("7) Afslut")

        valg = input("Tast dit valg: ")

        # 1: INDSÆT
        if valg == "1":
            print("\n--- INDSÆT PRODUKT ---")
            pid = int(input("ID: "))
            name = input("Navn: ")
            brand = input("Brand: ")
            weight = float(input("Vægt (kg): "))
            db.insert(pid=pid, name=name, brand=brand, weight=weight)
            print("Produkt indsat!")

        # 2: SLET
        elif valg == "2":
            print("\n--- SLET PRODUKT ---")
            pid = int(input("ID på produkt der skal slettes: "))
            db.delete(pid)
            print("Produkt slettet (hvis det fandtes).")

        # 3: OPDATER
        elif valg == "3":
            print("\n--- OPDATER PRODUKT ---")
            pid = int(input("ID på produkt der skal opdateres: "))
            name = input("Nyt navn: ")
            brand = input("Nyt brand: ")
            weight = float(input("Ny vægt (kg): "))
            db.update(pid, name, brand, weight)
            print("Produkt opdateret!")

        # 4: LOAD ALL
        elif valg == "4":
            print("\n--- ALLE PRODUKTER ---")
            produkter = db.load_all()
            for p in produkter:
                print(p)

        # 5: SØG VIA NAVN
        elif valg == "5":
            print("\n--- SØG EFTER PRODUKTER ---")
            keyword = input("Indtast søgeord: ")
            resultater = db.search(keyword)
            print(f"Fundet {len(resultater)} produkt(er):")
            for p in resultater:
                print(p)

        # 6: LOAD SPECIFIKT PRODUKT
        elif valg == "6":
            print("\n--- HENT PRODUKT VIA ID ---")
            pid = int(input("Indtast produkt ID: "))
            produkt = db.load(pid)
            print("Fundet:" if produkt else "Intet produkt fundet.")
            print(produkt)

        # 7: EXIT
        elif valg == "7":
            print("Program afsluttes...")
            break

        else:
            print("Ugyldigt valg. Prøv igen.")

menu()