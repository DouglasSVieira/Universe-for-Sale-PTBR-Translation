import json
import csv
import re
import os
import unicodedata

# Garante que o script rode na pasta raiz do projeto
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


arquivo_csv = 'TRABALHO_BASE_ESPANHOL.csv' 

# Configurado para atualizar os arquivos de ESPANHOL diretamente em Translation/
arquivos_saida = {
    'Translation/dlg_choose_es.json': 'Translation/dlg_choose_es.json',
    'Translation/dlg_dialoghi_es.json': 'Translation/dlg_dialoghi_es.json'
}

def remover_acentos_e_maiusculas(texto):
    if not isinstance(texto, str):
        return texto
    # Remove acentos para compatibilidade com o motor do jogo
    nfkd_form = unicodedata.normalize('NFKD', texto)
    texto_sem_acento = "".join([c for c in nfkd_form if not unicodedata.combining(c)])
    # Converte para MAIÚSCULAS
    return texto_sem_acento.upper()

def injetar_texto(data, file_id, novo_texto):
    try:
        indices = [int(i) for i in re.findall(r'\[(\d+)\]', str(file_id))]
        temp = data['data']
        for i in range(len(indices) - 1):
            temp = temp[indices[i]]
        # Aplica a limpeza antes de salvar no JSON
        temp[indices[-1]] = remover_acentos_e_maiusculas(novo_texto)
    except:
        pass

if os.path.exists(arquivo_csv):
    print(f"🚀 Iniciando exportação LIMPA (Sem acentos/MAIÚSCULAS) para o ESPANHOL...")
    try:
        linhas = ler_csv(arquivo_csv)
        col_id = 'File_ID'
        col_traducao = 'Traducao_PTBR' 
        
        for original, novo_nome in arquivos_saida.items():
            if os.path.exists(original):
                with open(original, 'r', encoding='utf-8') as f:
                    json_data = json.load(f)
                
                nome_simples = os.path.basename(original)
                dados_filtrados = [r for r in linhas if nome_simples in (r.get(col_id) or '')]
                
                for row in dados_filtrados:
                    texto = row.get(col_traducao) or ''
                    if texto != 'nan' and texto.strip() != "":
                        injetar_texto(json_data, row[col_id], texto)

                with open(novo_nome, 'w', encoding='utf-8') as f:
                    json.dump(json_data, f, ensure_ascii=False, indent='\t')
                print(f"✅ Arquivo LIMPO atualizado: {novo_nome}")
            else:
                print(f"⚠️ Arquivo base '{original}' não encontrado na pasta Translation/.")
                
    except Exception as e:
        print(f"❌ Erro crítico no processamento: {e}")
else:
    print(f"❌ Erro: Planilha '{arquivo_csv}' não encontrada na raiz.")