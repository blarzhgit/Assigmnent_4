kata_rahasia = "python"

while True:
    kata = input("Apa kata rahasianya? : ")
    if kata == kata_rahasia:
        print("benar")
        break
    else:
        print("salah")