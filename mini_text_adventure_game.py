print("--- Welcome to the Mini Adventure! ---")
print("Temukan kuncinya dan buka pintu untuk melarikan diri!")
print()

current_room = "perpustakaan"
inventaris = []

while True:
    if current_room == "perpustakaan":
        print("Kamu di perpustakaan")
        print("Ada pintu ke utara")

        if "kunci" not in inventaris:
            print("Ada sebuah kunci")
            print()

            command = input("Apa yang kamu lakukan? (ambil kunci)(pergi ke utara): ")
            print()

            if command == "ambil kunci":
                inventaris.append("kunci")
                print("Kamu mengambil kunci")
                print("Ada pintu ke utara")
                print()

                command = input("Apa yang kamu lakukan? (pergi ke utara): ")
                print()
                if command == "pergi ke utara":
                    current_room = "koridor"

            elif command == "pergi ke utara":
                current_room = "koridor"

        else:
            print()
            command = input("Apa yang kamu lakukan? (pergi ke utara): ")
            print()

            if command == "pergi ke utara":
                current_room = "koridor"

    elif current_room == "koridor":
        print("Kamu berada di koridor")
        print("Ada pintu besar yang terkunci di ujungnya")
        print("Satu-satunya jalan kembali adalah ke selatan")
        print()

        command = input("Apa yang kamu lakukan? (buka pintu)(kembali ke selatan): ")

        if command == "buka pintu":
            if "kunci" in inventaris:
                print("Pintu terbuka, KAMU MENANG!")
                break
            else:
                print("Kamu tidak punya kunci")

        elif command == "kembali ke selatan":
            current_room = "perpustakaan"
