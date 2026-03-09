# Dashboard Simples com Streamlit

## Descrição da Aplicação

Esta é uma aplicação Python simples criada com Streamlit para demonstrar um dashboard básico. O dashboard utiliza dados mock (fictícios) para exibir visualizações interativas, como gráficos de barras, tabelas e métricas. É ideal para protótipos rápidos de análise de dados ou demonstrações.

### Funcionalidades
- Exibição de dados em tabela
- Gráfico de barras para vendas mensais
- Métricas simples (total de vendas, etc.)
- Interface interativa com filtros básicos

## Ambiente Virtual (Virtual Environment)

O projeto utiliza um ambiente virtual Python (venv) para isolar as dependências. Isso garante que as bibliotecas instaladas não interfiram com outras aplicações no sistema. O ambiente virtual está localizado na pasta `.venv/`.

### Por que usar um ambiente virtual?
- Evita conflitos de versões entre pacotes
- Mantém o projeto organizado e reprodutível
- Facilita a instalação de dependências específicas

## Como Executar a Aplicação

### Pré-requisitos
- Python 3.7 ou superior instalado
- Git (opcional, para clonar o repositório)

### Passos para Execução

1. **Clone ou navegue até o repositório:**
   ```
   cd /caminho/para/o/projeto/sei
   ```

2. **Ative o ambiente virtual:**
   - No macOS/Linux:
     ```
     source .venv/bin/activate
     ```
   - No Windows:
     ```
     .venv\Scripts\activate
     ```

3. **Instale as dependências (se necessário):**
   ```
   pip install -r requirements.txt
   ```

4. **Execute a aplicação:**
   ```
   streamlit run app.py
   ```

### Execução com Docker

Se preferir executar em um container Docker (recomendado para isolamento e portabilidade):

1. **Pré-requisitos:**
   - Docker instalado no sistema

2. **Construa a imagem Docker:**
   ```
   docker build -t streamlit-dashboard .
   ```

3. **Execute o container:**
   ```
   docker run --rm --name dashboard-sei -p 8501:8501 streamlit-dashboard
   ```

4. **Acesse o dashboard:**
   - Abra o navegador e vá para `http://localhost:8501`

### Comandos Úteis
- Para parar a aplicação: Pressione `Ctrl + C` no terminal
- Para desativar o ambiente virtual: `deactivate`
- Para parar o container Docker: `docker stop <container_id>` (use `docker ps` para ver o ID)

## Estrutura do Projeto
- `app.py`: Código principal da aplicação Streamlit
- `requirements.txt`: Lista de dependências Python
- `Dockerfile`: Configuração para executar a aplicação em container Docker
- `readme.md`: Este arquivo de documentação
- `.venv/`: Ambiente virtual (não versionado)

## Contribuição
Sinta-se à vontade para contribuir com melhorias ou novas funcionalidades!