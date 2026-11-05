
def je_pitagorina_trojka(a,b,c):
    if (a**2 + b**2 == c**2) or (a**2 + c**2 == b**2) or (b**2 + c**2 == a**2):
        return True
    else:
        return False
    
def main():
    while True:
        a,b,c = input("unesi 3 stranice trokuta: ").split()
        a = int(a)
        b = int(b)
        c = int(c)
    
        if a <= 0:
            break
        if b <= 0:
            break
        if c <= 0:
            break
        else:
            print(je_pitagorina_trojka(a,b,c))
        
if __name__ == '__main__':
    main()        