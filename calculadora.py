def calcular_prova_final(media_parcial):
    
    #Calcula a nota necessária na prova final baseada nos pesos 7 e 3 da UESB. A função retorna uma mensagem indicando se o aluno já está aprovado, se precisa de uma nota específica ou se não tem chance de aprovação.
    
    if media_parcial >= 7.0:
        return "Você já está aprovado direto por média!"

    nota_necessaria = (50 - (7 * media_parcial)) / 3

    if nota_necessaria > 9.9:
        return f"Infelizmente você já reprovou! Não tem média de nota suficiente para fazer a prova final! (Mas converse com seu professor, vai que ele te dá uma chance!)"
    elif nota_necessaria <= 0:
        return "Sua média já garante a aprovação."
    else:
        return f"Você precisa tirar: {nota_necessaria:.1f}"


if __name__ == "__main__":
    print("====================== Calculadora de Prova Final ====================== ")
    try:
        # Recebe o input, substitui a vírgula e já converte para float
        e1 = float(input("Digite sua média da 1ª Unidade: ").replace(",", "."))
        e2 = float(input("Digite sua média da 2ª Unidade: ").replace(",", "."))
        e3 = float(input("Digite sua média da 3ª Unidade: ").replace(",", "."))

        # soma da média
        media = (e1 + e2 + e3) / 3

        resultado = calcular_prova_final(media)
        print(f"> {resultado}")

    except ValueError:
        print("> Erro: Por favor, insira um valor numérico válido.")