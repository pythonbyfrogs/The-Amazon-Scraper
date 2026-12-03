# 🐸 🐍 ⚙️

"The Amazon Scraper" é um web scraper feito com a biblioteca python "Selenium", o scraper coleta anúncios de produtos no marketplace Amazon e os salva em planilhas. Usuários podem escolher entre salvar as planilhas com os produtos em ".csv" ou ".xlsx", tornando mais fácil a procura e a administração dos produtos pesquisados. :)

# ⚙️ Instalação
### Pré-requisitos
* Python 3.12.3
* Git
* pip (pip3 in linux)
* Libraries in 'requirements.txt'

**Passos da Instalação**
1. Clone o repositório:
 ```bash
git clone https://github.com/pythonbyfrogs/The-Amazon-Scraper
cd "The Amazon Scraper"
```
2. Instale as dependências:
```bash
py -m pip install -r requirements.txt
```
- Linux e Mac OS:
```bash
python3 -m pip install -r requirements.txt
```
3. Rodando o scraper:
```bash
py main.py
```
- Linux e Mac OS:
```bash
python3 main.py
```

# 👀 Tech stack
### Estrutura
O módulo de raspagem de dados está localizado na pasta `Scraping`. A pasta `Config` armazena o web browser a ser utilizado em um arquivo `.json`, enquanto todos os produtos são salvos como `.csv` ou `.xlsx` na pasta `Dataframes`.
Aqui está a estrutura completa:
#
![Example of the Structure](assets/previewStructure.png)
#


### Confiabilidade
A veracidade ou a confiabilidade dos produtos coletados não é garantida pelo scraper, ele apenas coleta os anúncios presentes e os armazena em planilhas. Cheque o site original da Amazon para verificar os produtos.


### Sites
Os sites monitorados são:
* https://www.amazon.com.br/
* https://www.amazon.com/

### Funcionamento
![Example of the generated spreadsheet](assets/previewScraper.png)
**Fluxo do programa:**
```bash
[1] Start # Inicia o Scraping
[2] Switch Browser # Muda o web browser
[3] Exit # Encerra o programa
```
**Caso [1]:**
- Pergunta pelo marketplace Amazon.
- (Raspa-o)
- Pergunta pelo formato da planilha.

**Caso [2]:**
- Pergunta pelo web browser a ser utilizado
- Salva-o em Config/settings.json
### Beba mais água. 🥤
![Example of the generated spreadsheet](assets/previewCode.png)