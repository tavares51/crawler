Equity Finance Crawler

Descrição
----------
Este projeto é um crawler Python desenvolvido para coletar informações de ações do Yahoo Finance Screener. 
O sistema permite buscar ações por região (ex: Argentina) e extrair os seguintes dados de cada ação:

- symbol: símbolo da ação
- name: nome completo da empresa
- price: preço atual da ação

O projeto foi estruturado de forma modular, com suporte a logs, tratamento de erros e testes unitários, garantindo maior confiabilidade e facilidade de manutenção.

Funcionalidades
---------------
- Busca por região diretamente na URL ou via filtro
- Coleta de dados em múltiplas páginas automaticamente
- Logger profissional que salva registros em arquivo e exibe no console
- Estrutura modular para facilitar futuras implementações
- Testes unitários para garantir que o crawler funcione conforme esperado

Estrutura do Projeto
-------------------
crawler/
├── src/                 
│   ├── __init__.py
│   ├── crawler.py           # Classe principal do crawler
│   ├── driver.py            # WebDriver customizado
│   ├── parser_html.py       # Parser do HTML
│   └── logger_config.py     # Logger centralizado
├── tests/                   
│   ├── __init__.py
│   └── test_crawler.py      # Testes unitários
├── logs/                    # Logs gerados
├── data/                    # Dados retornados
├── main.py                  # Exemplo de execução
├── requirements.txt         # Dependências do projeto
└── README.txt               # Este arquivo

Como Usar
----------
1. Crie e ative um ambiente virtual:

Mac/Linux:
python -m venv .venv
source .venv/bin/activate

Windows:
python -m venv .venv
.venv\Scripts\activate

2. Instale as dependências:

pip install -r requirements.txt

3. Execute o crawler:

python main.py

Os resultados serão salvos em `data` e os logs em `logs/blogger.log`.

Exemplo de Saída (Argentina)
----------------------------
"symbol","name","price"
"AMX.BA","América Móvil, S.A.B. de C.V.","2089.00"
"NOKA.BA","Nokia Corporation","557.50"

Testes Unitários
----------------
Para garantir que o crawler está funcionando corretamente, foi criado um conjunto de testes unitários.

Executar todos os testes:

python -m unittest discover tests
