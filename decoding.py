chars = "abcçdefgğhıijklmnoöprsştuüvyz"
chars2 = "5930872416"
chars3 = "0123456789"
space = "~½|`"

sayi = [str(chars2.index(i)) + str(chars2.index(j)) for i in chars2 for j in chars2]

b = "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZ"
k = "!%+=)?(/&*_-><.;#[}:,é$]{'£€@"

def decrypt_text(text):
    dizi = []
    depo = []
    depo2 = []
    sayac = 0

    for i, char in enumerate(text):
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

    return ''.join(dizi)
input_file = input("Enter the name of the input file containing encrypted text: ")

try:
    with open(input_file, 'r',encoding='utf-8') as file:
        encrypted_text = file.read()
        decrypted_text = decrypt_text(encrypted_text)

    decrypted_inputfile = "decrypted_" + input_file

    with open(decrypted_inputfile, 'w',encoding='utf-8') as file:
        file.write(decrypted_text)
    print(f"Decrypted text has been written to '{decrypted_inputfile}'.")

except FileNotFoundError:
    print("File not found. Please check the file name and try again.")
ch=int(input("for encoding:0 for decoding:1 enter your choice"))
if(ch==0):
    print("after encoding file content")
    with open(decrypted_inputfile,'r',encoding='utf-8') as file:
        file_content=file.read()
        print(file_content)
else:
    print("after decoding file content ")
    with open(input_file,'r',encoding='utf-8') as file:
        file_content=file.read()
        print(file_content)


