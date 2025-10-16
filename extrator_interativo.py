from core import extrair_celulares_pdf, verificar_numeros_whatsapp
import json

def salvar_json(numeros_validados):
    """
    Pergunta ao usuário e salva a lista de números validados em um arquivo JSON.
    """
    if not numeros_validados:
        return

    while True:
        resposta = input("\nDeseja salvar os números validados em um arquivo JSON? (s/n): ").lower()
        if resposta in ['s', 'sim', 'n', 'nao']:
            break
        else:
            print("Resposta inválida. Por favor, digite 's' para sim ou 'n' para não.")

    if resposta in ['s', 'sim']:
        nome_arquivo = input("Digite o nome para o arquivo JSON (ex: validados.json): ")
        if not nome_arquivo.endswith('.json'):
            nome_arquivo += '.json'
        
        dados_para_salvar = [{"telefone": numero} for numero in numeros_validados]
        
        try:
            with open(nome_arquivo, 'w', encoding='utf-8') as f:
                json.dump(dados_para_salvar, f, indent=2, ensure_ascii=False)
            print(f"\nArquivo '{nome_arquivo}' salvo com sucesso no diretório atual!")
        except Exception as e:
            print(f"\nOcorreu um erro ao salvar o arquivo JSON: {e}")

if __name__ == "__main__":
    nome_instancia = input("Por favor, insira o nome da instância da API: ")
    caminho_do_arquivo = input("Agora, insira o caminho completo para o arquivo PDF: ")

    numeros_extraidos = extrair_celulares_pdf(caminho_do_arquivo)

    if numeros_extraidos:
        validados, invalidos = verificar_numeros_whatsapp(numeros_extraidos, nome_instancia)

        print("\n--- Resultados Finais ---")
        print(f"\nNúmeros Validados ({len(validados)}):")
        for numero in validados:
            print(numero)

        print(f"\nNúmeros Inválidos ou com Erro ({len(invalidos)}):")
        for numero in invalidos:
            print(numero)
        
        # Pergunta se deseja salvar o JSON
        salvar_json(validados)
    else:
        print("\nNenhum número de celular (Cel.) foi encontrado no documento.")