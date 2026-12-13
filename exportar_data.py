import json
import csv
import re
import os
import unicodedata

# Garante que o script rode na pasta raiz
os.chdir(os.path.dirname(os.path.abspath(__file__)))

def ler_csv(caminho):
    """Lê o CSV com a biblioteca padrão (sem pandas).

    Detecta o separador (, ou ;) como o pandas fazia com sep=None,
    para a planilha continuar abrindo mesmo se for salva pelo Excel.
    Retorna uma lista de dicionários {coluna: texto}.
    """
    with open(caminho, 'r', encoding='utf-8-sig', newline='') as f:
        # O separador é detectado só pelo cabeçalho: o Sniffer do csv
        # erra nas aspas escapadas ("") dos diálogos e quebra as linhas.
        cabecalho = f.readline()
        separador = max(',;\t|', key=cabecalho.count)
        f.seek(0)
        return list(csv.DictReader(f, delimiter=separador))


# Planilha exclusiva para dados de sistema
arquivo_csv = 'TRABALHO_DATA.csv'

# Arquivos que este script vai atualizar
arquivos_saida = {
    'Translation/data.json': 'Translation/data.json',
    'Translation/data_fix.json': 'Translation/data_fix.json'
}

def remover_acentos_e_maiusculas(texto):
    if not isinstance(texto, str): return texto
    nfkd_form = unicodedata.normalize('NFKD', texto)
    return "".join([c for c in nfkd_form if not unicodedata.combining(c)]).upper()

def injetar_texto(data, file_id, novo_texto):
    try:
        # Lógica para IDs complexos como ['scenes'][0]['text']
        chaves = re.findall(r"\[(?:'([^']+)'|(\d+))\]", file_id)
        temp = data
        for i in range(len(chaves) - 1):
            chave = chaves[i][0] if chaves[i][0] else int(chaves[i][1])
            temp = temp[chave]
        
        ultima_chave = chaves[-1][0] if chaves[-1][0] else int(chaves[-1][1])
        temp[ultima_chave] = remover_acentos_e_maiusculas(novo_texto)
    except Exception as e:
        print(f"⚠️ Erro ao injetar no ID {file_id}: {e}")

if os.path.exists(arquivo_csv):
    print(f"🚀 Iniciando exportação de DADOS ({arquivo_csv})...")
    try:
        linhas = ler_csv(arquivo_csv)
        
        for original, novo_nome in arquivos_saida.items():
            if os.path.exists(original):
                with open(original, 'r', encoding='utf-8') as f:
                    json_data = json.load(f)
                
                nome_simples = os.path.basename(original)
                # Filtra apenas as linhas que pertencem a este arquivo JSON
                dados_filtrados = [r for r in linhas if nome_simples in (r.get('File_ID') or '')]
                
                contador = 0
                for row in dados_filtrados:
                    texto = row.get('Traducao_PTBR') or ''
                    if texto != 'nan' and texto.strip() != "":
                        injetar_texto(json_data, row['File_ID'], texto)
                        contador += 1

                with open(novo_nome, 'w', encoding='utf-8') as f:
                    json.dump(json_data, f, ensure_ascii=False, indent='\t')
                print(f"✅ Arquivo atualizado: {novo_nome} ({contador} linhas)")
            else:
                print(f"⚠️ Arquivo base '{original}' não encontrado.")
                
    except Exception as e:
        print(f"❌ Erro crítico: {e}")
else:
    print(f"❌ Erro: Planilha '{arquivo_csv}' não encontrada.")