from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from typing import List
import os
import tempfile
import shutil
from core import extrair_celulares_pdf, verificar_numeros_whatsapp

app = FastAPI()

@app.post("/extract-and-verify/")
async def extract_and_verify(
    file: UploadFile = File(..., description="Arquivo PDF para extrair os números."),
    nome_instancia: str = Form(..., description="Nome da instância da API para verificação.")
):
    """
    Extrai números de celular de um arquivo PDF, verifica no WhatsApp e retorna os resultados.
    """
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Formato de arquivo inválido. Por favor, envie um PDF.")

    # Cria um arquivo temporário para salvar o PDF
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            shutil.copyfileobj(file.file, tmp)
            tmp_path = tmp.name
    finally:
        file.file.close()

    try:
        # Extrai os números do PDF
        numeros_extraidos = extrair_celulares_pdf(tmp_path)
        if not numeros_extraidos:
            return {"validados": [], "invalidos": [], "mensagem": "Nenhum número de celular encontrado no documento."}

        # Verifica os números
        validados, invalidos = verificar_numeros_whatsapp(numeros_extraidos, nome_instancia)

        return {
            "validados": validados,
            "invalidos": invalidos
        }
    except Exception as e:
        # Em caso de erro no processamento, retorna um erro HTTP
        raise HTTPException(status_code=500, detail=f"Ocorreu um erro interno: {str(e)}")
    finally:
        # Garante que o arquivo temporário seja removido
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
