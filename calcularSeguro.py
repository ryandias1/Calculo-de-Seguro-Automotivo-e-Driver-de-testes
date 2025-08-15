def entrada_dados():
    valorCarro = float(input("Valor de mercado do carro: "))
    sexo = input("Sexo(F,M): ").strip().upper()
    anosSemSeguro = int(input("Anos sem uso do seguro: "))
    return valorCarro, sexo, anosSemSeguro

def checar_valores(valorCarro, sexo, anosSemSeguro):
    if valorCarro < 0:
        return -2
    elif valorCarro < 3000:
        return -1
    elif sexo != "F" and sexo != "M":
        return -4
    elif anosSemSeguro < 0:
        return -3
    else:
        return 0

def mostrar_erro(saida):
    mensagensErro = {
        -1: "Valor do carro abaixo de 3000. Seguro indisponivel.",
        -2: "Valor do carro invalido.",
        -3: "Numero de anos invalido.",
        -4: "Sexo invalido."
    }
    print(mensagensErro.get(saida))
        
def calcular_desconto(sexo, anosSemUso):
    porcentagemDesconto = 2 if sexo == "F" else 0
    if anosSemUso > 0 and anosSemUso <= 9:
        porcentagemDesconto += anosSemUso
    elif anosSemUso == 10:
        porcentagemDesconto += 9 + 0.5
    elif anosSemUso == 11:
        porcentagemDesconto += 9 + 1
    elif anosSemUso > 11:
        porcentagemDesconto += 10
    return porcentagemDesconto
        
def calcular_valor_seguro(valorCarro, sexo, anosSemUso):
    valorSeguro = valorCarro/10
    desconto = calcular_desconto(sexo, anosSemUso)
    valorSeguro = valorSeguro - ((valorSeguro/100)*desconto)
    return valorSeguro

def exec_principal():
    print("="*60)
    print("CÁLCULO DE SEGURO AUTOMOTIVO")
    print("="*60)
    
    valorCarro, sexo, anosSemUso = entrada_dados()
    print("-"*60)
    
    saida = checar_valores(valorCarro, sexo, anosSemUso)
    if saida == 0:
        valorSeguro = calcular_valor_seguro(valorCarro, sexo, anosSemUso)
        print(f"Com base nas informações fornecidas, seu valor de seguro será: R${valorSeguro:.2f}")
    else:
        mostrar_erro(saida)
    
    print("-"*60)
    print("Programa finalizado!")
    print("="*60)

if __name__ == "__main__":
    exec_principal()