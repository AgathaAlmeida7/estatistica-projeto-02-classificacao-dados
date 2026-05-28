# Estatística Aplicada — Classificação de Dados

## 📘 Sobre o projeto

Este projeto foi desenvolvido com o objetivo de estudar os fundamentos da Estatística Descritiva, com foco na classificação estatística de variáveis.

O sistema organiza diferentes tipos de dados em uma estrutura estatística utilizando Python e Pandas, permitindo identificar:

* Categoria da variável
* Tipo da variável
* Escala estatística
* Definições conceituais
* Exemplos práticos

Além disso, o projeto também realiza:

* organização tabular dos dados
* interpretação estatística
* exportação em CSV
* versionamento profissional com Git e GitHub

---

# 🎯 Objetivo do projeto

O principal objetivo deste projeto é aprofundar o entendimento sobre:

* Variáveis qualitativas
* Variáveis quantitativas
* Escalas estatísticas
* Organização de dados
* Estruturação tabular
* DataFrames com Pandas

O projeto foi criado como parte prática do módulo de Fundamentos da Estatística.

---

# 🧠 Conceitos estatísticos abordados

## 📌 Variáveis Qualitativas

Representam categorias ou classificações.

### Tipos:

* Nominal → não possuem ordem
* Ordinal → possuem hierarquia

### Exemplos:

* Curso
* Nível de satisfação

---

## 📌 Variáveis Quantitativas

Representam valores numéricos.

### Tipos:

* Discretas → representam contagens
* Contínuas → representam medidas

### Exemplos:

* Idade
* Altura
* Temperatura

---

# 📊 Escalas Estatísticas

## 🔹 Escala Nominal

Utilizada para categorias sem ordem.

Exemplo:

* Curso

---

## 🔹 Escala Ordinal

Possui hierarquia ou classificação.

Exemplo:

* Nível de satisfação

---

## 🔹 Escala Intervalar

Possui diferenças matemáticas, mas não possui zero absoluto.

Exemplo:

* Temperatura

---

## 🔹 Escala Razão

Possui zero absoluto e permite proporções matemáticas.

Exemplo:

* Idade
* Altura

---

# 🗂️ Estrutura do Projeto

```text
estatistica-projeto-02-classificacao-dados/
│
├── data/
│   └── processed/
│       ├── classificacao_variaveis.csv
│       └── organizacao_variaveis.csv
│
├── src/
│   ├── planejamento_estatistica.py
│   └── organizacao_variaveis.py
│
├── venv/
│
├── .gitignore
│
└── README.md
```

---

# ⚙️ Tecnologias utilizadas

* Python
* Pandas
* Git
* GitHub
* VS Code

---

# 🚀 Etapas do Projeto

## ✅ 1. Planejamento Estatístico

Nesta etapa foi criada a primeira classificação das variáveis estatísticas utilizando DataFrame.

Foi realizada:

* criação do dicionário de dados
* organização tabular
* exportação inicial em CSV

---

## ✅ 2. Organização das Variáveis

Nesta etapa o projeto foi enriquecido estatisticamente.

Foi realizada:

* separação entre categorias
* identificação do tipo da variável
* aplicação das escalas estatísticas
* inclusão de definições
* inclusão de exemplos
* interpretação estatística

---

## ✅ 3. Exportação dos Dados

Os dados organizados foram exportados em formato CSV para a pasta:

```text
data/processed/
```

---

# 📋 Explicação da Tabela Estatística

| Coluna    | Significado                            |
| --------- | -------------------------------------- |
| Variável  | Nome do dado analisado                 |
| Categoria | Qualitativa ou Quantitativa            |
| Tipo      | Nominal, Ordinal, Discreta ou Contínua |
| Escala    | Forma matemática de interpretação      |
| Definição | Explicação conceitual                  |
| Exemplo   | Aplicação prática da variável          |

---

# 📄 Exemplo da Tabela Gerada

| Variável    | Categoria    | Tipo     | Escala     |
| ----------- | ------------ | -------- | ---------- |
| Idade       | Quantitativa | Contínua | Razão      |
| Curso       | Qualitativa  | Nominal  | Nominal    |
| Temperatura | Quantitativa | Contínua | Intervalar |

---

# 💻 Como executar o projeto

## 📌 1. Clonar o repositório

```bash
git clone https://github.com/AgathaAlmeida7/estatistica-projeto-02-classificacao-dados.git
```

---

## 📌 2. Entrar na pasta do projeto

```bash
cd estatistica-projeto-02-classificacao-dados
```

---

## 📌 3. Criar ambiente virtual

```bash
python -m venv venv
```

---

## 📌 4. Ativar ambiente virtual

### Windows

```bash
venv\Scripts\activate
```

---

## 📌 5. Instalar dependências

```bash
pip install pandas
```

---

## 📌 6. Executar os scripts

### Planejamento estatístico

```bash
python src/planejamento_estatistica.py
```

### Organização das variáveis

```bash
python src/organizacao_variaveis.py
```

---

# 📊 Resultados do Projeto

O projeto gera:

* tabelas estatísticas organizadas
* interpretações conceituais
* arquivos CSV estruturados
* documentação estatística

---

# 📚 Aprendizados

Durante o desenvolvimento deste projeto foram praticados:

* Fundamentos da Estatística
* Classificação de variáveis
* Escalas estatísticas
* Estruturação de DataFrames
* Manipulação de CSV
* Organização de projetos Python
* Git e GitHub
* Versionamento de código
* Estrutura profissional de projetos

---

# 🌐 Versionamento

O projeto foi desenvolvido utilizando fluxo profissional com branches:

* feature/planejamento-estatistico
* feature/organizacao-varaiveis
* feature/documentacao-readme

Utilizando:

* commits semânticos
* pull requests
* merge entre branches
* sincronização com GitHub

---

# 👩‍💻 Autora

Agatha Almeida

GitHub:
https://github.com/AgathaAlmeida7

Objetivo profissional:
Formação em Ciência de Dados com foco em Estatística, Python e Análise de Dados.
