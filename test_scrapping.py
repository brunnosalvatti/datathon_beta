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



# Obtenção de Links (AGORA PELO STRONG)
for strong in soup.find_all("strong"):   # Procura todos os <strong>

    text = strong.get_text(strip=True)  # Texto do strong (onde está o ano)
    match = re.search(r"(20\d{2})", text)

    if match:
        year = int(match.group(1))

        a = strong.find("a", href=True)  # Procura <a> dentro do <strong>

        if a:
            href = a["href"]

            # Corrigir link relativo
            if href.startswith("/"):
                href = "https://prefeitura.sp.gov.br" + href

            dic_year_link[year] = href
        else:
            print(f"Link não encontrado dentro do <strong>: {text}")



# Ordenação de Dicionário 
dic_year_link = dict(sorted(dic_year_link.items(), reverse=True))

# Aquisição do Último Ano
dic_year_link = dict(list(dic_year_link.items())[:1])

print("\nDicionário final:")
for ano, link in dic_year_link.items():
    print(f"{ano}: {link}")




# Criação da Pasta Downloads
os.makedirs("test_data", exist_ok=True)

# Para Cada Diferente Ano, Acessa o Link e Faz Download na Pasta 'downloads'
for ano, link in dic_year_link.items():
    try:
        print(f"\nBaixando {ano}...")
        
        with requests.get(link, headers=headers, stream=True) as r:
            if r.status_code != 200:
                print(f"Erro ao baixar {ano}")
                continue
            
            filepath = os.path.join("test_data", f"Ano_Referencia_{ano}.xlsx")
            
            # Conteúdo É Usado para Escrever Arquivo 
            with open(filepath, "wb") as f:
                for chunk in r.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
        
        print(f"{ano} baixado com sucesso")

    except Exception as e:
        print(f"Erro em {ano}: {e}")