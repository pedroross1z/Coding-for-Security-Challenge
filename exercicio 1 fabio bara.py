#CRITÉRIOS PARA DEFINIÇÃO DA IDADE

# 2 anos será bebê
# 10 anos será criança
# 17 será adolescente
# 25 será adulto
# 70 será idoso

def definidor_de_idade(idade_em_anos, int = 0):
    if idade_em_anos < 0 and idade_em_anos > 120:
        return "Idade inválida"
    elif idade_em_anos <= 2:
        return "bebê"
    elif idade_em_anos >= 3 and idade_em_anos <= 10:
        return "criança"
    elif idade_em_anos >= 11 and idade_em_anos <= 17:
        return "Adolescente"
    elif idade_em_anos >= 18 and idade_em_anos <= 59:
        return "Adulto"
    elif idade_em_anos >= 60 and idade_em_anos <= 100:
        return "Idoso"
    
print ("Olá você está no definidor de idade pro max")
idade_em_anos = int (input("Digite sua idade em anos"))
print ("Você é", definidor_de_idade (idade_em_anos))



                   