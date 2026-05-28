import pandas as pd

#CONSTRUINDO TABELA ESTATISTICA ENRIQUECIDA

dados={
    "Variavel":[
        "Idade",
        "Numero de filhos",
        "Curso",
        "Nivel de satisfação",
        "Temperatura",
        "Altura"
    ],
    "Categoria":[
        "Quantitativa",
        "Quantitativa",
        "Qualitativa",
        "Qualitativa",
        "Quantitativa",
        "Quantitativa"
    ],
    "Tipo":[
        "Contínua",
        "Discreta",
        "Nominal",
        "Ordinal",
        "Contínua",
        "Contínua"
    ],
    "Escala":[
        "Razão",
        "Razão",
        "Nominal",
        "Ordinal",
        "Intervalar",
        "Razão"
    ],
    "Definicao":[
        "Pode assumir qualquer valor numérico ao longo de um intervalo",
        "Representa contagens inteiras",
        "Representa categorias sem ordem",
        "Representa categorias com hierarquia",
        "Possui diferenças matematicas sem zero absoluto",
        "Representa medidas continuas com zero absoluto"
    ],
    "Exemplo":[
        "18,5 anos",
        "2 filhos",
        "ADS, Direito,Medicina",
        "Ruim, Bom , Excelente",
        "20° C , 30° C",
        "1,75 m"
    ]
}

#CRIANDO O DATAFRAME

df=pd.DataFrame(dados)
print(df.to_string())
#ira ser mostrado uma classificacao bem mais profissional

#JUSTIFICANDO ESTATISTICAMENTE CADA CLASSIFICACAO

#adicionando separador visual

print("\n INTERPRETAÇÃO ESTATISTICA:\n")
print("Variaveis quantitativas representam valores numericos")
print("Elas permitem calculos matematicos,medias e analises estatisticas")
print("\n Variaveis qualitativas representam categorias")
print("Elas sao utilizadas para classificar informações")
print("\n Escalas estatisticas definem como os dados podem ser interpretados matematicamente")
print("A escala nominal identifica categorias")
print("A  escala ordinal define hierarquia")
print("A escala intervalar possui diferenças matematicas sem zero absoluto ")
print("A escala razao possui zero absoluto e permite proporções")


#exportando o csv enriquecido para a pasta processed

df.to_csv(
    "data/processed/organizacao_variaveis.csv",
    index=False
)

print("\n Csv estatistico exportado com sucesso!")

