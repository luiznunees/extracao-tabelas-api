import re
import PyPDF2
import os
import requests
import json
from urllib.parse import quote

def extrair_celulares_pdf(caminho_pdf):
    """
    Extrai e formata números de celular (Cel.) de um arquivo PDF.
    """
    celulares_encontrados = []
    if not os.path.exists(caminho_pdf):
        print(f"Erro: Arquivo não encontrado em '{caminho_pdf}'")
        return celulares_encontrados

    try:
        with open(caminho_pdf, 'rb') as arquivo_pdf:
            leitor_pdf = PyPDF2.PdfReader(arquivo_pdf)
            texto_completo = ""
            for pagina in leitor_pdf.pages:
                texto_completo += pagina.extract_text() + " "
            
            regex_celular = re.compile(r'Cel\.:\s*((?:\(?\d{2}\)?\s?)?\d{4,5}[-.\s]?\d{4})')
            matches = regex_celular.findall(texto_completo)
            
            for numero in matches:
                # Limpa o número, deixando apenas dígitos
                num_limpo = re.sub(r'\D', '', numero)
                # Se tiver 10 (sem o 9 inicial) ou 11 dígitos (com o 9), considera DDD + número e adiciona o código do país 55
                if len(num_limpo) in [10, 11]:
                    num_limpo = '55' + num_limpo
                
                # Adiciona à lista apenas se tiver um formato válido (55 + DDD + numero)
                if num_limpo.startswith('55') and len(num_limpo) in [12, 13]:
                    celulares_encontrados.append(num_limpo)

    except Exception as e:
        print(f"Ocorreu um erro ao processar o arquivo PDF: {e}")

    return sorted(list(set(celulares_encontrados)))

def verificar_numeros_whatsapp(numeros, nome_instancia):
    """
    Verifica uma lista de números usando a API da Evolution, analisando o JSON de resposta.
    """
    instancia_codificada = quote(nome_instancia)
    url = f"https://evo.vps.zapbroker.dev/chat/whatsappNumbers/{instancia_codificada}"
    headers = {
        'Content-Type': 'application/json',
        'apikey': '429683C4C977415CAAFCCE10F7D57E11'
    }
    
    numeros_validados = []
    numeros_invalidos = []

    print(f"\nVerificando {len(numeros)} número(s) na instância '{nome_instancia}'...")

    for numero in numeros:
        payload = json.dumps({"numbers": [numero]})
        
        try:
            response = requests.post(url, headers=headers, data=payload, timeout=15)
            
            if response.status_code in [200, 201]:
                try:
                    response_data = response.json()
                    # A API retorna uma lista, verificamos o primeiro (e único) resultado
                    if response_data and isinstance(response_data, list) and response_data[0].get("exists") is True:
                        numeros_validados.append(numero)
                        print(f"  - {numero}: Válido (Existe no WhatsApp)")
                    else:
                        numeros_invalidos.append(numero)
                        print(f"  - {numero}: Inválido (Não existe no WhatsApp)")
                except (json.JSONDecodeError, IndexError, KeyError):
                    numeros_invalidos.append(numero)
                    print(f"  - {numero}: Inválido (Resposta da API inesperada)")
            else:
                numeros_invalidos.append(numero)
                print(f"  - {numero}: Inválido (API retornou status {response.status_code})")

        except requests.exceptions.RequestException as e:
            print(f"  - Erro de conexão ao verificar o número {numero}: {e}")
            numeros_invalidos.append(numero)
            
    return numeros_validados, numeros_invalidos
