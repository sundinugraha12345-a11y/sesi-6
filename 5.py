while True:
    print("--- MENU ---")
    print("1. Halo")
    print("2. Keluar")
    
    pilihan = input("Pilih menu (1/2): ")

    if pilihan == "1":
        print("Halo User")
    elif pilihan == "2":
        print("Program berhenti")
        break 
    else:
        print("Pilihan tidak tersedia, silakan coba lagi.")