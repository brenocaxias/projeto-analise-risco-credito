# Projeto de Análise de Risco de Crédito End-to-End

##  Objetivo do Projeto

Este projeto demonstra um fluxo completo de análise de dados para concessão de crédito, desde a engenharia dos dados brutos até a criação de um modelo preditivo com Machine Learning. O objetivo é simular um desafio real de negócio, aplicando habilidades em Engenharia de Dados, Análise de Crédito e Ciência de Dados para construir uma solução que minimize o risco de inadimplência para uma instituição financeira.

---

##  Estrutura do Projeto

O repositório está organizado da seguinte forma:

- **/dados**: Contém os dados brutos (`application_record.csv`, `credit_record.csv`), os dados consolidados (`dados_consolidados.csv`) e o banco de dados final (`banco_credito.db`).
- **/scripts**: Contém o script de ETL (`etl.py`) responsável por extrair, transformar e carregar os dados.
- **/notebooks**: Contém os Jupyter Notebooks com as análises:
  - `analise_exploratoria.ipynb`: Focado na exploração dos dados, visualização e criação de uma política de crédito baseada em regras.
  - `modelagem_credito.ipynb`: Focado na construção e avaliação do modelo de Machine Learning.
- `README.md`: Esta documentação.
- `.gitignore`: Especifica os arquivos que não devem ser enviados para o repositório.
- `requirements.txt`: Lista das bibliotecas Python necessárias para executar o projeto.

---

##  Tecnologias Utilizadas

- **Linguagens:** Python, SQL
- **Bibliotecas Principais:** Pandas, SQLAlchemy, Scikit-learn, Matplotlib, Seaborn
- **Ferramentas:** Jupyter Notebook, Git & GitHub

---

##  Como Executar o Projeto

Para executar este projeto localmente, siga os passos abaixo:

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git](https://github.com/SEU-USUARIO/SEU-REPOSITORIO.git)
    cd SEU-REPOSITORIO
    ```

2.  **Crie e ative um ambiente virtual:**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # Mac/Linux
    source venv/bin/activate
    ```

3.  **Instale as dependências:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Execute o pipeline de ETL para criar o banco de dados:**
    ```bash
    python scripts/etl.py
    ```

5.  **Inicie o Jupyter Lab (ou use o editor de sua preferência) para ver as análises:**
    ```bash
    jupyter lab
    ```
    Navegue até a pasta `notebooks` para abrir e executar os arquivos `.ipynb`.

---

##  Resultados

A análise foi dividida em duas abordagens: uma política de crédito baseada em regras e um modelo de Machine Learning.

### Política de Crédito Simples
- A política manual, baseada em regras de renda e tempo de emprego, mostrou-se pouco eficaz, aprovando um número significativo de clientes de alto risco e gerando prejuízo.

### Modelo de Machine Learning (Regressão Logística)
- O modelo preditivo demonstrou uma performance muito superior.
- **Métrica Chave (Recall):** O modelo foi capaz de identificar **83%** dos clientes de alto risco, um resultado excelente para a mitigação de perdas.
- **AUC-ROC Score:** **0.8142**, indicando uma ótima capacidade de discriminação entre clientes bons e ruins.

O modelo de Machine Learning provou ser uma solução robusta e eficaz para a tomada de decisão, superando amplamente a abordagem manual.