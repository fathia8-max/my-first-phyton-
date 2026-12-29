nilaiawal=[]

while True:
    data = int(input("Masukkan nilai anda:"))
    if data >0:
        break

    nilaiawal.append(data)
      
print("Nilai pertama:", nilaiawal)

if len(nilaiawal) >0:
    print("Nilai paling kecil:", min(nilaiawal))
else:
    print("nilai paling besar:", max(nilaiawal))