print("================================")
print("       CAESAR CIPHER TOOL       ")
print("================================")
print("1. Encrypt a message")
print("2. Decrypt a message")
print("3. Exit")

Choice = int(input("Enter user choice:"))
if Choice == 1:
    print("encryption selected.")
    user = str(input("Enter a string:"))
    print("----------Encrypting Message----------")
    print("Encrypted value:")
    for i in user:
        if (i.isupper()):
            ascii_val=(ord(i))
            encrypted_val = chr((ascii_val - 65 + 3) % 26 + 65)
            print(encrypted_val,end ="")
        elif(i.islower()):
            low_ascii=(ord(i))
            low_encrypt = chr((low_ascii - 97 + 3) % 26 + 97)
            print(low_encrypt,end="")
        else:
            print(i,end="")
elif Choice == 2:
    print("decryption selected.")
    de_user = str(input("Enter message to decrypt:"))
    print("----------Decrypting message----------")
    print("decrypted message")
    for i in de_user:
        if(i.isupper()):
            de_asciival =(ord(i))
            decrypted_val =chr((de_asciival - 65 - 3) % 26 + 65)
            print(decrypted_val,end="")
        elif(i.islower()):
            low_ascii_de = (ord(i))
            low_decrypt = chr((low_ascii_de - 97 -3) % 26 + 97)
            print(low_decrypt,end="")
        else:
            print(i,end="")
elif Choice == 3:
    print("Exit.")
else:
    print("Invalid")




