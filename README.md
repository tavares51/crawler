## Finance Equity Screener Crawler

Este projeto implementa um crawler em Python para extração de dados do Yahoo Finance Equity Screener. A solução foi desenvolvida utilizando Selenium WebDriver para lidar com páginas com carregamento dinâmico via JavaScript.

O objetivo principal é coletar dados de ações filtradas por região (por exemplo, Argentina), estruturando as informações em um DataFrame e permitindo a exportação dos resultados para arquivos CSV.

Estrutura do Projeto

src/
- crawler.py
- driver.py
- parser_html.py
- logger_config.py

tests/
- test_crawler.py
- output/

requirements.txt <br>
config.py <br>
main.py <br>
README.txt

====================================================================

Inicialização <br>
pip install -r requirements.txt  <br>

Testes Unitários <br>
python -m unittest discover tests  <br>

Execução <br>
python main.py 

====================================================================

Autor

Victor Tavares
