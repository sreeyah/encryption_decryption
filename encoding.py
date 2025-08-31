import random
choice=int(input("for encoding:0 decoding:1 enter your choice"))
if(choice==0):
    chars = "!%+=)?(/&*_-><.;#[}:,é$]{'£€@"
    chars2 = "5930872416"
    space = "~½|`"
    b = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
    k = "abcçdefgğhıijklmnoöprsştuüvyz"
    sayi = [str(chars2.index(i)) + str(chars2.index(j)) for i in chars2 for j in chars2]
    def encrypt_char(char, index):
        if char in k:
           m = chars[(k.index(char) + depo.get(char, 0)) % 29]
           sayac = sayi[depo.get(char, 0)]
           return [str(chars2[int(q)]) + random.choice(chars) for q in str(sayac)] + [m, random.choice(chars2)]
        elif char == " ":
           return [random.choice(space) + random.choice(chars2)]
        elif char in b:
           buyuk = k[b.index(char) - 5]
           return [buyuk, random.choice(chars2)]
        elif char in chars:
           ozel = b[chars.index(char) + 3]
           return [ozel, random.choice(chars2)]
        return []

    giris = input("Enter the text to be encrypted:\n")
    dizi = []
    depo = {}
    for char in giris:
       dizi.extend(encrypt_char(char, giris.count(char)))
       depo[char] = depo.get(char, 0) + 1
    print("\n" + ''.join(dizi))
else:
   chars = "abcçdefgğhıijklmnoöprsştuüvyz"
   chars2 = "5930872416"
   chars3 = "0123456789"
   space = "~½|`"
   sayi = [str(chars2.index(i)) + str(chars2.index(j)) for i in chars2 for j in chars2]
   b = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
   k = "!%+=)?(/&*_-><.;#[}:,é$]{'£€@"
   giris = input("Enter the text to be decrypted:\n")
   dizi = []
   depo = []
   depo2 = []
   sayac = 0
   for i, char in enumerate(giris):
      if char in b:
        ozel = k[(b.index(char) - 3) % 29]
        dizi.append(ozel)

      elif char in chars:
        z = b[(chars.index(char) + 5) % 29]
        dizi.append(z)

      elif char in space:
        dizi.append(" ")

      elif i % 2 == 0 and char.isdigit():
        y = chars3[chars2.index(char)]
        sayac = int(str(depo2[0]) + str(y)) if depo2 else int(str(y))
        depo2.append(y)

      elif i % 2 == 0 and char in k:
        n = chars[(k.index(char) - sayac) % 29]
        depo.append(n)
        dizi.append(n)
        depo2 = []
   print("\n" + ''.join(dizi))

