# Finance Equity Screener Crawler · Python + Selenium

> **Portfolio case** by [Victor Tavares](https://github.com/tavares51) · Automation, data extraction and integrations · Available for freelance and remote contracts
> 🇧🇷 [Resumo em português](#-resumo-em-português)

A crawler that extracts stock data from the Yahoo Finance Equity Screener, a JavaScript-heavy page that cannot be scraped with plain HTTP requests. It drives a real browser with Selenium, filters equities by region (e.g. Argentina), parses the results into a pandas DataFrame and exports them to CSV. Built for a technical challenge, it is the same approach I use in client automations that pull data from portals without an API.

## How it works

```mermaid
flowchart LR
    M[main.py] --> D[driver.py<br/>headless Chrome via webdriver-manager]
    D --> C[crawler.py<br/>apply region filter, paginate]
    C --> P[parser_html.py<br/>BeautifulSoup → DataFrame]
    P --> O[(CSV output)]
    L[logger_config.py] -.-> C
```

```
src/
├── crawler.py         navigation, filters and pagination
├── driver.py          WebDriver setup
├── parser_html.py     HTML parsing into structured rows
└── logger_config.py   logging
tests/                 unit tests
config.py              region and output settings
main.py                entry point
```

## Stack

Python · Selenium · webdriver-manager · BeautifulSoup · pandas · unittest / pytest

## Run it

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python main.py                          # results saved as CSV
python -m unittest discover tests       # tests
```

---

## 🇧🇷 Resumo em português

Robô em **Python + Selenium** que coleta dados de ações no Yahoo Finance (página dinâmica, que não funciona com requisições simples), filtra por região, organiza em DataFrame com pandas e exporta para CSV, com logs e testes unitários. É o mesmo tipo de solução que uso para automatizar a coleta de dados em portais que não oferecem API.

---

## Work with me · Trabalhe comigo

Need to automate data collection, reports or integrations between systems?

📧 [vhstavares@gmail.com](mailto:vhstavares@gmail.com) · 💼 [LinkedIn](https://www.linkedin.com/in/victor-hugo-soares-tavares-642255160/) · 🌐 [V2 Aliança](https://v2alianca.com.br/quem-somos)
