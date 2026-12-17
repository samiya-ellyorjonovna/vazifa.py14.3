ism = input("Isminn kirit: ")
unlilar = "aeiouo'AEIOUO'"
sanoq = 0

for harf in ism:
    if harf.isalpha() and harf not in unlilar:
        print(harf)
        sanoq += 1
    if sanoq == 3:
        break
