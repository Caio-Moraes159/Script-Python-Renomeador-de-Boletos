import os
import fitz

def encontrar_indice_nome_referencia(pdf_exemplo_path, nome_referencia):
    try:
        with fitz.open(pdf_exemplo_path) as pdf_file:
            texto = ""
            for page in pdf_file:
                texto += page.get_text()

            linhas = texto.split('\n')
            for i, linha in enumerate(linhas):
                if nome_referencia.lower() in linha.lower():
                    print(f"Nome de referência encontrado na linha {i}: {linha.strip()}")
                    return i  # Retorna o índice da linha do nome
    except Exception as e:
        print(f"Erro ao processar o arquivo exemplo {pdf_exemplo_path}: {e}")
    return None

def extrair_nome_pagador_por_indice(pdf_path, indice_nome):
    try:
        with fitz.open(pdf_path) as pdf_file:
            texto = ""
            for page in pdf_file:
                texto += page.get_text()

            linhas = texto.split('\n')
            if indice_nome < len(linhas):
                nome_pagador = linhas[indice_nome].strip()
                nome_pagador = nome_pagador.split('(')[0].strip()
                return nome_pagador
    except Exception as e:
        print(f"Erro ao processar o arquivo {pdf_path}: {e}")
    return None

def renomear_boletos_com_referencia():
    diretorio_boletos = "/home/caio-moraes/Desktop/Projects/Renomear_boletos_codigo/boletos_aqui"
    pdf_exemplo = os.path.join(diretorio_boletos, "ANTENOR HENRIQUE ALEIXO FILHO.pdf")  # <- Nome do boleto de exemplo
    nome_referencia = "ANTENOR HENRIQUE ALEIXO FILHO"  # <- Nome do pagador no exemplo

    if not os.path.exists(pdf_exemplo):
        print(f"O boleto de exemplo '{pdf_exemplo}' não foi encontrado.")
        return

    indice_nome = encontrar_indice_nome_referencia(pdf_exemplo, nome_referencia)
    if indice_nome is None:
        print("Não foi possível encontrar o nome do pagador no boleto de exemplo.")
        return

    print(f"Usando índice {indice_nome} para buscar os nomes dos pagadores.")

    for filename in os.listdir(diretorio_boletos):
        if filename.endswith(".pdf") and filename != "boleto_exemplo.pdf":
            pdf_path = os.path.join(diretorio_boletos, filename)
            print(f"Processando: {filename}")
            nome_pagador = extrair_nome_pagador_por_indice(pdf_path, indice_nome)
            if nome_pagador:
                novo_nome = f"{nome_pagador}.pdf"
                contador = 1
                while os.path.exists(os.path.join(diretorio_boletos, novo_nome)):
                    novo_nome = f"{nome_pagador} - {contador}.pdf"
                    contador += 1
                try:
                    os.rename(pdf_path, os.path.join(diretorio_boletos, novo_nome))
                    print(f"Renomeado para: {novo_nome}")
                except Exception as e:
                    print(f"Erro ao renomear {filename}: {e}")
            else:
                print(f"Não foi possível extrair o nome para: {filename}")

if __name__ == "__main__":
    renomear_boletos_com_referencia()
