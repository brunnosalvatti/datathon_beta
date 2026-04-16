import requests
from bs4 import BeautifulSoup
import re
import os

# URL Base
url = "https://prefeitura.sp.gov.br/fazenda/w/acesso_a_informacao/31501"

# Header para Requests
headers = {"User-Agent": "Mozilla/5.0"}

# Acesso ao Link via Requests para Obtenção de HTML
response = requests.get(url, headers=headers)
response = response.text

# Dissolução do Conteúdo HTML
soup = BeautifulSoup(response, "html.parser")

# Criação do Dicionário Ano - Link
dic_year_link = {}



# Obtenção de Links
for a in soup.find_all("a", href=True):            # Cria uma Lista com Todos os href
    href = a["href"]                               # href Recebe o Elemento Referente ao Link

    if ".xlsx" in href.lower() and "itbi" in href.lower():   # Se Houver .xlsx no Link (Indicativo de Planilha):
        strong = a.find_previous("strong")                   # Encontre o Primeiro <Strong> Antes
        
        if strong:
            text = strong.get_text(strip=True)              # Se Existir um Strong Antes, Receba o Texto desse Strong
            match = re.search(r"(20\d{2})", text)           # Verifica se Existe Compatibilidade do Conteúdo com o Ano
            
            if match:                                       # Se Existir Compaptibilidade, o Dicionário É Construído
                year = int(match.group(1))      
                dic_year_link[year] = href
            else:
                print(f"Ano não encontrado no <strong>: {text}")    # Se Não, Ano / Strong Não Encontrado
        else:
            print(f"<strong> não encontrado para link: {href}")     




# Ordenação de Dicionário 
dic_year_link = dict(sorted(dic_year_link.items(), reverse=True))

# Aquisição dos Últimos 3 Anos
dic_year_link = dict(list(dic_year_link.items())[:3])

print("\nDicionário final:")
for ano, link in dic_year_link.items():
    print(f"{ano}: {link}")




# Criação da Pasta Downloads
os.makedirs("downloads", exist_ok=True)

# Para Cada Diferente Ano, Acessa o Link e Faz Download na Pasta 'downloads'
for ano, link in dic_year_link.items():
    try:
        print(f"\nBaixando {ano}...")
        
        with requests.get(link, headers=headers, stream=True) as r:
            if r.status_code != 200:
                print(f"Erro ao baixar {ano}")
                continue
            
            filepath = os.path.join("downloads", f"Ano_Referencia_{ano}.xlsx")
            
            # Conteúdo É Usado para Escrever Arquivo 
            with open(filepath, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
        
        print(f"{ano} baixado com sucesso")

    except Exception as e:
        print(f"Erro em {ano}: {e}")