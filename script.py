import os 
import pandas as pd

dataset_path = r"C:\Users\derick_engles\Downloads\biprojects\fastfood_assessment"


""" Search the files inside of the folder
file = os.listdir(dataset_path)
print(file)"""

df = pd.read_csv("fastfood_vendas.csv")

"""
PARA CALCULAR 10 LOJAS QUE MAIS LUCRARAM

# Calcular valores por linha
df["venda_total"] = df["preco_unitario"] * df["quantidade"]
df["custo_total"] = df["custo_unitario"] * df["quantidade"]
df["lucro"] = df["venda_total"] - df["custo_total"]

# Agrupar por loja
df_lojas = df.groupby("loja")[["venda_total", "custo_total", "lucro"]].sum().reset_index() # basicamente, o reset_index cria a coluna "loja", pois sem ele, será apenas uma coluna de índice.
# O sum serve para somar todos os venda_total, custo_total e lucro de cada linha

# Ordenar o dataframe pelas lojas que mais lucraram
df_lojas = df_lojas.sort_values(by="lucro", ascending=False)

# Selecionar as 10 mais lucrativas - Não há 10, mas assim que fariamos para obter as 10
top_10_lojas = df_lojas.head(10)

# Salvar o CSV
top_10_lojas.to_csv("top_10_lojas_mais_lucrativas.csv", index=False, encoding="utf-8")

print(top_10_lojas)
"""

"""
# Os 10 produtos mais consumidos

# pegar todos os produtos e averiguar o consumo total feito em cada linha. Após isso, somar esse consumo final para obter uma lista e dela destacar os 10 mais consumidos 
# df com colchetes gera um novo DataFrame temporário contendo apenas as colunas selecionadas.
df["quantidade_consumida"] = df["quantidade"] # Quero destacar o quanto foi consumido de cada produto
df["total_consumido"] = df["preco_unitario"] * df["quantidade"] # Precisa ser de cada linha, pois cada linha pode ter um diferente preço cobrado para um mesmo produto e tem uma quantidade consumido diferente com toda certeza

df_produtos = df.groupby("produto")[["total_consumido", "quantidade_consumida"]].sum().reset_index()
#Você está agrupando todas as linhas que têm o mesmo valor na coluna "produto". Em seguida, somando todas as colunas numéricas total_consumido e quantidade_consumida para cada grupo.

df_produtos = df_produtos.sort_values(by="total_consumido", ascending=False) # ordem decrescente do total consumido

top_10_produtos = df_produtos.head(10) # destacar o 10 mais consumidos

top_10_produtos.to_csv("top_10_produtos_mais_consumidos.csv", index=False)

print(top_10_produtos)"""

"""
### As 10 lojas que tiveram maior custo ###

# Cacular valores por linha
df_top_10_lojas = pd.read_csv("top_10_lojas_mais_lucrativas.csv")
df_filtrado_por_custo = df_top_10_lojas.drop(columns=["venda_total", "lucro"])
df_filtrado_por_custo = df_filtrado_por_custo.sort_values(by="custo_total", ascending=False)
top_10_lojas_com_mais_custo = df_filtrado_por_custo.head(10) 
top_10_lojas_com_mais_custo.to_csv("top_10_lojas_com_mais_custo.csv", index=False)"""


"""
#### Pensando em algo mais completo - Gerar um DataFrame com a quantidade, venda_total e custo_total de cada produto em cada loja
# Criar colunas de venda total e custo total por linha
df["venda_total"] = df["preco_unitario"] * df["quantidade"]
df["custo_total"] = df["custo_unitario"] * df["quantidade"]
df["lucro_total"] = df["venda_total"] - df["custo_total"] 
# Agrupar por produto e loja e somar quantidade, venda total e custo total
df_produto_loja = df.groupby(["produto", "loja"])[["quantidade", "venda_total", "custo_total", "lucro_total"]].sum().reset_index()

# Renomear colunas para deixar claro
df_produto_loja = df_produto_loja.rename(columns={
    "quantidade": "quantidade_total",
    "venda_total": "venda_total_produto",
    "custo_total": "custo_total_produto",
    "lucro_total": "lucro_total_produto"                                                                         
})

# Salvar em CSV
df_produto_loja.to_csv("consumo_produto_por_loja.csv", index=False, encoding="utf-8")

print(df_produto_loja.head())"""

"""
# Produto mais e menos consumido por loja

# Para cada loja: produto mais consumido
df_consumo_produto_por_loja = pd.read_csv("consumo_produto_por_loja.csv")
mais_consumido = df_consumo_produto_por_loja.loc[
    df_consumo_produto_por_loja.groupby("loja")["quantidade_total"].idxmax()
].reset_index(drop=True)

mais_consumido = mais_consumido.rename(columns={"produto": "produto_mais_consumido"})

# Para cada loja: produto menos consumido
menos_consumido = df_consumo_produto_por_loja.loc[
    df_consumo_produto_por_loja.groupby("loja")["quantidade_total"].idxmin()
].reset_index(drop=True)

menos_consumido = menos_consumido.rename(columns={"produto": "produto_menos_consumido"})

# Juntar em um único DataFrame
resultado = mais_consumido[["loja", "produto_mais_consumido"]].merge(
    menos_consumido[["loja", "produto_menos_consumido"]],
    on="loja"
)

# Salvar em CSV
resultado.to_csv("produto_mais_menos_consumido_por_loja.csv", index=False)

print(resultado)"""
