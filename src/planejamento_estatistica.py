#criando estrutura inicial python

import pandas as pd

#dataframe-> quadro de dados

dados = {
    "Variavel": [
        "Idade",
        "Numero de filhos",
        "Curso",
        "Nivel de satisfação",
        "Temperatura",
        "Altura"
    ],
    "Tipo de variavel": [
        "Quantitativa contínua",
        "Quantitativa discreta",
        "Qualitativa nominal",
        "Qualitativa ordinal",
        "Quantitativa contínua",
        "Quantitativa contínua"
    ],
    "Escala": [
        "Razão",
        "Razão",
        "Nominal",
        "Ordinal",
        "Intervalar",
        "Razão"
    ],

    "Descricao":[
        "Pode assumir valores decimais ao longo do tempo",
        "Representa contagem inteira de filhos",
        "Representa categorias sem hierarquia",
        "Representa categorias  com ordem",
        "Possui intervalos iguais,mas sem zero absoluto",
        "Pode assumir medidas contínuas"
    ]
}

#escala de medida-como os valores se relacionam matematicamente(minha maior duvida)

#dados tabulares sao padrao na estatistica



df=pd.DataFrame(dados)
#pandas transforma o dicionario em estatistica estruturada
#os dataframes eles permitem:
#1-organizar tabelas
#2-permitem analise 
#3-exportar csv
#4-fazer filtros
#5-fazer estatistica
#6-fazer graficos

#exportar csv significa,transofmrar nossa tabela em um arquivo real de dados
#transformando o dicionario em tabela estatistica profissional

print(df.to_string())#mostrando na tela o resultado
#melhorando o visual no terminal
#forçando o pandas a imprimir a tabela inteira formatada


#TRANSFORMANDO ESSA TABELA EM UM ARQUIVO DE DADOS REAL(EXPORTAR EM CSV)
#pq se nao a tabela so existira enquanto o codigo rodar

#EXPORTANDO O CSV

df.to_csv(
    "data/processed/classificacao_variaveis.csv",
    index=False
)
print("\n CSV exportado com sucesso!!!")

#df.to_csv->manda o dataframe para um csv
#"data/processed.."->define onde salvar
#index=False-> impede aquelas numeracoes de linha na tabela tabular

