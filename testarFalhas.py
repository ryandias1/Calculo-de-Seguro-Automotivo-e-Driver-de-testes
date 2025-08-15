from calcularSeguro import checar_valores, calcular_valor_seguro, entrada_dados

def status_teste(saida, saida_esperada, status):
    msg = f"Saida Produzida: {saida} x Saida Esperada: {saida_esperada}. STATUS: {status}."
    return msg

def driver_de_testes(valor,sexo,anos,saida_esperada):
    saida = checar_valores(valor, sexo, anos)
    if saida != 0:
        status = "OK" if saida == saida_esperada else "FALHA"
        return status_teste(saida, saida_esperada, status)
    else:
        saida = calcular_valor_seguro(valor, sexo, anos)
        status = "OK" if saida == saida_esperada else "FALHA"
        return status_teste(saida, saida_esperada, status)

def execTestes():
    print("="*50)
    print("DRIVER DE TESTES")
    print("="*50)
    try:
        numTestes = int(input("Quantos testes deseja rodar? "))
    except ValueError:
        print("Número de testes inválido!")
        return
    resultados = {}
    
    for n in range(numTestes):
        print("\n" + "-"*50)
        print(f"TESTE {n + 1}")
        print("-"*50)
        try:
            valor, sexo, anos = entrada_dados()
            saida_esperada = float(input("Digite a saída esperada: "))
        except ValueError:
            print("Entrada inválida! Pulando este teste.")
            resultados[n + 1] = "ENTRADA INVÁLIDA"
            continue
        resultados[n + 1] = driver_de_testes(valor, sexo, anos, saida_esperada)
    
    print("\n" + "="*50)
    print("RESULTADOS DOS TESTES")
    print("="*50)
    for r, v in resultados.items():
        print(f"Teste {r} -> {v}")
    print("="*50)
    print("Todos os testes finalizados!")

if __name__ == "__main__":
    execTestes()
