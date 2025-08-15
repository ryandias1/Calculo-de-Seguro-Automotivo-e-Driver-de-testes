from calcularSeguro import checar_valores, calcular_valor_seguro, entrada_dados

def status_teste(saida, saida_esperada, status):
    msg = f"Saida Produzida: {saida} x Saida Esperada: {saida_esperada}. STATUS: {status}."
    return msg

def driver_de_testes(valor,sexo,anos,saida_esperada):
    saida = checar_valores(valor,sexo,anos)
    if saida != 0:
        if saida != saida_esperada:
            return status_teste(saida, saida_esperada, "FALHA")
        else:
            return status_teste(saida, saida_esperada, "OK")
    else:
        saida = calcular_valor_seguro(valor,sexo, anos)
        if saida == saida_esperada:
            return status_teste(saida, saida_esperada, "OK")
        else:
            return status_teste(saida, saida_esperada, "FALHA")

def execTestes():
    print("="*50)
    print("DRIVER DE TESTES")
    print("="*50)
    numTestes = int(input("Quantos testes deseja rodar? "))
    resultados = {}
    
    for n in range(numTestes):
        print("\n" + "-"*50)
        print(f"TESTE {n + 1}")
        print("-"*50)
        valor, sexo, anos = entrada_dados()
        saida_esperada = float(input("Digite a saída esperada: "))
        resultados[n + 1] = driver_de_testes(valor, sexo, anos, saida_esperada)
    
    print("\n" + "="*50)
    print("RESULTADOS DOS TESTES")
    print("="*50)
    for r, v in resultados.items():
        print(f"Teste {r} -> {v}")
    print("="*50)
    print("Todos os testes finalizados!")

execTestes()
