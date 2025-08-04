# 🌦️ Weather Pipeline com Apache Airflow

Pipeline de dados com Airflow para extrair, processar e salvar dados meteorológicos da cidade de São Luís (BR) usando a API OpenWeatherMap.

## 🔧 Tecnologias
- Apache Airflow
- Python
- SQLite
- OpenWeatherMap API

## 🔄 Fluxo do Pipeline
1. Extrai dados meteorológicos via API
2. Processa (ex: imprime umidade no log)
3. Armazena os dados em um banco SQLite (`weather.db`)

## 📁 Estrutura do Projeto
- `dags/`: contém o DAG principal
- `plugins/`: extensões customizadas (vazia)
- `config/`: arquivos de configuração do Airflow (não versionados)
- `logs/`: arquivos de log gerados em execução (não versionados)          

## ▶️ Como rodar
1. Subir o ambiente
   `docker-compose up airflow-init`
   `docker-compose up`
2. Clone o repositório
3. Instale as dependências: `pip install -r requirements.txt`
4. Copie o DAG para a pasta `dags/` do seu ambiente Airflow
5. Inicie o Airflow
6. Configure a conexão `openweathermap` no Airflow com:
   - **Conn ID**: `openweathermap`
   - **Type**: `HTTP`
   - **Host**: `https://api.openweathermap.org`
   - **Extra**:
     ```json
     { "api_key": "SUA_CHAVE_AQUI" }
     ```

## ✅ Resultado
A cada execução, os dados da previsão do tempo são inseridos em `weather.db`.

