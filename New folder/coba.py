# angka = 3
# angka2 = 5 + angka
# print(angka)

# #DataList
# nama = ["Adel","Airis","Bina","Boby"]
# nama.append("Beny")
# print(nama) 
# print(len(nama))

#[ Variabel dan Tipe Data ]======================(Tugas 1)========================#
variabel_int = 12345
variabel_str = "coba"
variabel_bool= True
variabel_list= ["rosi","gesang"]

print("Value : ",variabel_int," Class : ",type(variabel_int))
print("Value : ",variabel_str," Class : ",type(variabel_str))
print("Value : ",variabel_bool," Class : ",type(variabel_bool))
print("Value : ",variabel_list," Class : ",type(variabel_list))

print("===========================================================")

#[ List dan Manipulasi ]======================(Tugas 1)========================#

barang = ["beras_Merah","minyak_Goreng","telur_Puyuh"]
harga = [12000,17000,24000]

barang.extend (["Gula_merah","Teh"])
harga.extend ([15000,20000])

for item in barang,harga:
    print(item)

print("===========================================================")

#[ Dictionary ]======================(Tugas 1)========================#

harga_belanjaan = {
    "beras_Merah": 12000,
    "minyak_Goreng": 17000,
    "telur_Puyuh": 24000,
    "gula_Merah": 15000,
    "Teh": 20000
}
import roman
for i, (barang,harga) in enumerate (harga_belanjaan.items(),start=1):
    print(f"{roman.toRoman(i)} . {barang} = Rp{harga}") 

# value = harga / key = barang
total = sum(harga_belanjaan.values())
print(f"Total harga = Rp{total}")

print("===========================================================")

#[ Fungsi ]======================(Tugas 1)========================#

def hitung_persegi (panjang,lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

panjang = int(input("Masukan panjang = "))
lebar   = int(input("Masukan Lebar   = "))

luas,keliling = hitung_persegi(10,5)
print(f"Luas persegi panjang = {luas}")
print(f"Keliling persegi panjang = {keliling}")

print("===========================================================")

#[ Percabangan ]======================(Tugas 1)========================#

usia = int(input("Masukan usia Kamu = "))
if usia <= 13 :
    print("“Anak - Anak”")
elif usia <= 24 :
    print("“Remaja”")
elif usia <= 29 :
    print("“Dewasa”")
elif usia <= 50:
    print("“Lansia”")
else:
    print("YAHAHAHAA TUAA LU WIRR")