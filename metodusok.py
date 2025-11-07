import random
import time
def elso():
    kerdes = int(input("Adj meg egy számot: "))
    i =0
    while kerdes != 0:
        kerdes = int(input("Adj meg egy számot: "))
        i+=1
    print(f"Ennyi számot írtál be: {i}")    

def masodik():
    szoveg = input("Add meg a szöveget: ")
    save = ""
    hossz = 0
    while szoveg.strip().lower() not in ("vege", "vége"):
        if len(szoveg) > hossz:
            hossz = len(szoveg)
            save = szoveg
        szoveg = input("Add meg a szöveget: ")
    print()
    print(f"A leghosszabb szó amit beírtál: {save} és {hossz} karakter hosszú.")

def harmadik():
    kerdes = int(input("Add meg a számodat: "))
    while kerdes > 0:
        kerdes = int(input("Add meg a számodat: "))
    print(f"A negatív számjegyed: {kerdes}")
        
def negyedik():
    titkos_jelszo = "python123"
    kerdes = input("Add meg a jelszót: ")
    while not (kerdes == titkos_jelszo):
        kerdes = input("Add meg a jelszót: ")
    print(f"Kitaláltad: {titkos_jelszo}")

def otodik():
    kerdes = int(input("Add meg a számodat: "))
    i = 0
    while not(kerdes%2 == 0):
        kerdes = int(input("Add meg a számodat: "))
        i+=1
    print(f"Beírtál egy páros számot: {kerdes}, ennyi próbálkozással: {i+1}")

def hatodik():
    maganhangzok = "aáeéiíoóöőuúüű"
    kerdes = input("Add meg a karaktert: ")
    i = 0
    while not (len(kerdes) > 1 or kerdes.lower() in maganhangzok):
        i+=1
        kerdes = input("Add meg a karaktert: ")
    print(f"Magánhangzó: {kerdes}, ennyi próbálkozással: {i+1}")

def hetedik():
    osszeg = 0
    kerdes = int(input("Add meg a számodat: "))
    osszeg+=kerdes
    while not(osszeg >= 50):
        kerdes = int(input("Add meg a számodat: "))
        osszeg+=kerdes
    print(f"Az összeadásaid eredménye (nagyobb mint 50): {osszeg}")
        
# FOR CIKLUSOSAK

def for_elso():
    nevek = ""
    for i in range(0,5):
        nev = input("Add meg a nevet: ")
        if i < 4:
            nevek+=(nev+", ")
        else: 
            nevek+=(nev)
    print(f"Ezek a megadott nevek: {nevek}")

def for_masodik():
    legnagyobb = 0
    for i in range(0,10):
        szam = random.randint(1,6)
        if szam > legnagyobb:
            legnagyobb = szam
    print(f"A legnagyobb dobott számod: {legnagyobb}")
def for_harmadik():
    dobasok = ""
    for i in range(0,8):
        szam = random.randint(1,2)
        if i == 7:
            if szam == 1:
                dobasok+=("Fej")
            else:
                dobasok+=("Írás")
        else:
            if szam == 1:
                dobasok+=("Fej, ")
            else:
                dobasok+=("Írás, ")
    print(dobasok)
def for_negyedik():
    n = int(input("Add meg a db számot: "))
    eredmeny = 0
    for i in range(0,n):
        szam = int(input("Add meg a számodat: "))
        eredmeny+=szam
    print(f"Ennyi a számaid összege: {eredmeny}")

def for_otodik():
    meddig = int(input("Mennyiről kezdődjön: "))
    print()
    print("Visszaszámlálás")
    for i in range(meddig,-1, -1):
        print(i)
        time.sleep(1)
    print("done")

def for_hatodik():
    for i in range(0,5):
        szam = random.randint(3,9)
        for i in range(0,szam): 
            print("-",end="")
        print()
            
def for_hetedik():
    szavak = ""
    for i in range(0,5):
        szo = input("Add meg a szót: ")
        if i == 4:
            szavak+=(szo)
        else:   
            szavak+=(szo+"*")
    print(f"A szavaid: {szavak}")

# 3. típusú feladatok

def harmadik_elso():
    szamok = ""
    for i in range(10,21):
        if i == 20:
            print(i)
        else:    
            print(i,end="*")

def harmadik_masodik():
    """ a = random.randint(-10, 10)
    b = random.randint(-10, 10)

    line = ""
    kisebb = min(a,b)
    nagyobb = max(a,b)
    
    for i in range(kisebb,nagyobb+1):
        print("-", end="")
        if kisebb 
     """
""" Ezt megkell majd csinalni """

    
    
def harmadik_harmadik():
    oszthatoak = ""
    oszto = int(input("Add meg az osztódat: "))
    for i in range(10,101):
        if i%oszto == 0:
            oszthatoak+=str(i)+" "
    print(oszthatoak)
        
def harmadik_negyedik():
    for i in range(1,51):
        print(f"{i} négyzete: {i*i}")
           
def harmadik_otodik():
    n = random.randint(10,20)
    osszeg=0
    for i in range(1,n+1):
        osszeg += i
    print(f"n = {n}, összeg = {osszeg}")

def harmadik_hatodik():
    alap = 3
    for csillagok in range(3, 12, 2):
        for i in range(0,csillagok):
            print("*",end="")
        print()

def harmadik_hetedik():
    szo1 = input("Add meg az első szót: ")
    szo2 = input("Add meg a második szót: ")
    hossz1 = len(szo1)
    hossz2 = len(szo2)
    while hossz1 != hossz2:
        if hossz1 > hossz2:
            print(szo1)
            print(szo2+"*"*(hossz1-hossz2))
            hossz2 = hossz1
        elif hossz2 > hossz1:
            print(szo1+"*"*(hossz2-hossz1))
            print(szo2)
            hossz1 = hossz2
        else:
            print(szo1)
            print(szo2)
