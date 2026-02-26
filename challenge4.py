total_item_terjual = 0

def proses_pesanan(pelanggan, *args, **kwargs):
    global total_item_terjual
    
    print(f"Nama Pelanggan: {pelanggan}")
    
    print("Daftar Pesanan:")
    for item in args:
        print(f"- {item}")

    if kwargs:
        print("Catatan Tambahan:")
        for key, value in kwargs.items():
            print(f"- {key}: {value}")

    total_item_terjual += len(args)
    print(f"Total item terjual saat ini: {total_item_terjual}")
    print("-" * 40)

proses_pesanan("Naufal", "Teh", "Nasi Goreng", gula="Extra", pedas=True)