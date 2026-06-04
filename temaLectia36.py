"""
CERINTA PRINCIPALA:
Scrieti un program care copiaza automat fisiere dintr-un folder in altul, 
dar numai daca acestea respecta anumite conditii (de exemplu: doar fisierele .pdf care sunt mai noi de 3 zile). 
Totul trebuie construit folosind Programarea Orientata pe Obiecte (OOP).

TASK-URI DE REZOLVAT:

1. Clasa pentru Reguli: 
Creeaza o clasa care defineste o "regula". Aceasta trebuie sa contina logica de a filtra un fisier in functie de:
- Extensia sa (ex: acceptam doar .txt sau .docx).
- Vechimea sa (ex: acceptam doar fisiere modificate in ultimele 48 de ore).

2. Clasa Manager: 
Creeaza o clasa care coordoneaza intregul proces. La initializare, trebuie sa primeasca calea catre folderul sursa si calea catre folderul destinatie.
 De asemenea, trebuie sa aiba o metoda prin care sa poata primi si stoca regulile create la Task-ul 1.

3. Logica de copiere:
Scrie o metoda in clasa Manager care sa scaneze efectiv folderul sursa. Pentru fiecare fisier gasit, verifica daca respecta vreo regula.
 Daca da, copiaza-l in folderul destinatie.

4. Fisierul de Raport (Log-ul):
La finalul procesului de copiere, programul trebuie sa genereze automat un fisier text (ex: raport_backup.txt) in care sa scrie: 
data la care s-a rulat programul, numarul total de fisiere copiate cu succes si daca au existat erori.

HINT-URI TEHNICE:
- Voi decideti exact cum se numesc clasele si metodele.
- Veti avea nevoie sa importati modulele: 'os', 'shutil' si 'datetime'.
- Pentru a va verifica codul, creati manual un folder cu cateva fisiere diverse, setati o regula simpla si vedeti daca programul muta doar ce trebuie.
"""



import os
import shutil
from datetime import datetime, timedelta


# =========================
# Clasa pentru reguli
# =========================
class Regula:
    def __init__(self, extensii_acceptate, ore_maxime):
        """
        extensii_acceptate -> lista de extensii ex: [".pdf", ".txt"]
        ore_maxime -> cate ore vechi poate avea fisierul
        """

        self.extensii_acceptate = extensii_acceptate
        self.ore_maxime = ore_maxime

    def verifica(self, cale_fisier):
        """
        Returneaza True daca fisierul respecta regula
        """

        # verificare extensie
        extensie = os.path.splitext(cale_fisier)[1]

        if extensie not in self.extensii_acceptate:
            return False

        # verificare data modificarii
        timp_modificare = os.path.getmtime(cale_fisier)
        data_modificare = datetime.fromtimestamp(timp_modificare)

        limita_timp = datetime.now() - timedelta(hours=self.ore_maxime)

        if data_modificare < limita_timp:
            return False

        return True


# =========================
# Clasa Manager
# =========================
class BackupManager:
    def __init__(self, folder_sursa, folder_destinatie):
        self.folder_sursa = folder_sursa
        self.folder_destinatie = folder_destinatie
        self.reguli = []

        self.fisiere_copiate = 0
        self.erori = []

    def adauga_regula(self, regula):
        self.reguli.append(regula)


    def copiaza_fisiere(self):

    # cream folderul destinatie daca nu exista
        if not os.path.exists(self.folder_destinatie):
            os.makedirs(self.folder_destinatie)

    # parcurgem fisierele din folderul sursa
        for nume_fisier in os.listdir(self.folder_sursa):

            cale_completa = os.path.join(
                self.folder_sursa,
                nume_fisier
        )

        # verificam daca este fisier
        if os.path.isfile(cale_completa):

            try:    

                     # verificam regulile
                for regula in self.reguli:

                    if regula.verifica(cale_completa):

                        destinatie = os.path.join(
                            self.folder_destinatie,
                            nume_fisier
                        )

                        shutil.copy2(
                            cale_completa,
                            destinatie
                        )

                        self.fisiere_copiate += 1

                        print(f"Fisier copiat: {nume_fisier}")

                        break

            except Exception as e:
                self.erori.append(
                    f"Eroare la fisierul {nume_fisier}: {str(e)}"
                )




"""
    def copiaza_fisiere(self):
      
        # Scaneaza folderul sursa si copiaza fisierele
       # care respecta cel putin o regula.
       

        # verificam daca exista folderul destinatie
        if not os.path.exists(self.folder_destinatie):
            os.makedirs(self.folder_destinatie)

        # parcurgem toate fisierele
        for nume_fisier in os.listdir(self.folder_sursa):

            cale_completa = os.path.join(self.folder_sursa, names.txt)

            # verificam daca este fisier
            if os.path.isfile(cale_completa):

                try:
                    # verificam toate regulile
                    for regula in self.reguli:

                        if regula.verifica(cale_completa):

                            destinatie = os.path.join(
                                self.folder_destinatie,
                                nume_fisier
                            )

                            shutil.copy2(cale_completa, destinatie)

                            self.fisiere_copiate += 1

                            print(f"Fisier copiat: {nume_fisier}")

                            # daca respecta o regula nu mai verificam restul
                            break

                except Exception as e:
                    self.erori.append(
                        f"Eroare la fisierul {nume_fisier}: {str(e)}"
                    )

    def genereaza_raport(self):
        """
        # Creeaza fisierul raport_backup.txt
        
    with open("raport_backup.txt", "w", encoding="utf-8") as raport:

    raport.write("===== RAPORT BACKUP =====\n")
    raport.write(f"Data rulare: {datetime.now()}\n\n")

    raport.write(
                f"Numar fisiere copiate: {self.fisiere_copiate}\n\n")

    if self.erori:
        raport.write("Erori:\n")

    for eroare in self.erori:
        raport.write(f"- {eroare}\n")
    else:
        raport.write("Nu au existat erori.\n")


# =========================
# Program principal
# =========================

# folderele folosite
folder_sursa = "sursa"
folder_destinatie = "backup"

# cream managerul
manager = BackupManager(folder_sursa, folder_destinatie)

# cream regula:
# acceptam doar fisiere .pdf si .txt
# modificate in ultimele 48 ore
regula1 = Regula(
    extensii_acceptate=[".pdf", ".txt"],
    ore_maxime=48
)

# adaugam regula
manager.adauga_regula(regula1)

# rulam copierea
manager.copiaza_fisiere()

# generam raportul
manager.genereaza_raport()

print("Proces finalizat.")
"""

Explicația claselor
1. Clasa Regula

Această clasă:

păstrează extensiile acceptate;
păstrează limita de timp;
verifică dacă un fișier respectă regula.

Metoda importantă:

verifica()
2. Clasa BackupManager

Această clasă:

gestionează folderele;
stochează regulile;
copiază fișierele;
generează raportul final.

Metode importante:

adauga_regula()
copiaza_fisiere()
genereaza_raport()
Structura recomandată pentru test

Creează manual:

proiect/
│
├── sursa/
│   ├── test1.pdf
│   ├── test2.txt
│   ├── imagine.jpg
│
├── backup/
│
└── program.py

Rulezi:

python program.py
Exemplu de raport generat
===== RAPORT BACKUP =====
Data rulare: 2026-05-23 14:20:10

Numar fisiere copiate: 2

Nu au existat erori.
Concepte OOP folosite
Clase
Obiecte
Constructor (__init__)
Încapsulare
Liste de obiecte
Metode


"""