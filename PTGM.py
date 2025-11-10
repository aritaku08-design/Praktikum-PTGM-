# kalkulator_percabangan.py
def main():
    print("Kalkulator Sederhana")
    print("Operasi: +  -  *  /  %  ^ (pangkat)")
    
    a_input = input("Masukkan angka pertama: ").strip()
    b_input = input("Masukkan angka kedua: ").strip()
    op = input("Masukkan operator: ").strip()

    # konversi ke float dengan validasi sederhana
    try:
        a = float(a_input)
        b = float(b_input)
    except ValueError:
        print("Input angka tidak valid. Gunakan angka yang benar.")
        return

    # percabangan untuk operasi
    if op == "+":
        hasil = a + b
    elif op == "-":
        hasil = a - b
    elif op == "*" or op.lower() == "x":
        hasil = a * b
    elif op == "/":
        if b == 0:
            print("Error: Pembagian dengan nol tidak diperbolehkan.")
            return
        hasil = a / b
    elif op == "%":
        if b == 0:
            print("Error: Modulus dengan nol tidak diperbolehkan.")
            return
        hasil = a % b
    elif op == "^" or op.lower() == "pangkat":
        hasil = a ** b
    else:
        print("Operator tidak dikenali.")
        return

    # tampilkan hasil rapi: jika bilangan bulat tampilkan tanpa .0
    if hasil.is_integer():
        print("Hasil:", int(hasil))
    else:
        print("Hasil:", hasil)

if __name__ == "__main__":
    main()