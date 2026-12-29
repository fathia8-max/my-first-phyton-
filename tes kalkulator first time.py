

angka1=float(input("angka:"))
operator = input("operasi:")
angka2= float(input("angka:"))




match operator:
    case "+":
       hasil=angka1 + angka2
       simbol=operator

    case "-":
        hasil=angka1-angka2
        simbol=operator

    case "/":
        hasil=angka2/angka2
        simbol=operator

    case "*":
        hasil=angka1*angka2
        simbol=operator

    case "**":
        hasil=angka1**angka2
        simbol=operator

print(f"{angka1} {simbol} {angka2} = {hasil}")