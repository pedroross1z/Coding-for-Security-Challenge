def imc(peso, altura):
    conta = peso / (altura**2)
    return conta 


def diagnóstico (imc):
    if imc <= 23 and imc <=29.4:
        return "Peso normal"
    elif imc >= 29.5 and imc <= 40.4:
     return "Sobrepeso"
    elif imc >= 40.5:
        return "Estado de obesidade"
    

print ("Olá, você está no calculador de IMC Master")

peso = float (input ("Digite seu peso em KGs"))

altura = float (input ("Digite sua altura"))

valor_do_imc = imc(peso,altura)

diagnostico = diagnóstico(valor_do_imc)

print (f"Perfeito, seu IMC é  {valor_do_imc:.1f}")

print("Seu diagnóstico é ",(diagnostico))