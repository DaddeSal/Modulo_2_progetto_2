import pandas as pd
import numpy as np
import json


# Dataset ordini CSV
ordini = pd.DataFrame({
    
    "ClienteID": np.random.randint(1,5001,100000),
    "ProdottoID": np.random.randint(1,21,100000),
    "Quantità": np.random.randint(1,1000,100000),
    "Data_ordine": pd.to_datetime("2026-01-01") + pd.to_timedelta(np.random.randint(0, 150, size=100000), unit="D")

})
ordini.to_csv("ordini.csv", index=False)

# Dataset prodotti JSON
prodotti = pd.DataFrame({
    "ProdottoID": np.arange(1,21),
    "Categoria": np.random.choice(["A","B","C"], 20),
    "PrezzoUnitario": np.random.rand(20)*100
})
prodotti.to_json("prodotti.json", orient="records")

# Dataset clienti CSV
clienti = pd.DataFrame({
    "ClienteID": np.arange(1,5001),
    "Nome": ["Cliente_"+str(i) for i in range(1,5001)],
    "Segmento": np.random.choice(["Premium","Standard"], 5000),
    "Regione": np.random.choice(["Lazio","Lombardia","Piemonte","Marche"],5000)
})
clienti.to_csv("clienti.csv", index=False)

df_ordini = pd.read_csv("ordini.csv", parse_dates=["Data_ordine"])
df_prodotti = pd.read_json("prodotti.json")
df_clienti = pd.read_csv("clienti.csv")

df_unito = df_ordini.merge(df_clienti, on="ClienteID", how="left")
df_unito = df_unito.merge(df_prodotti, on="ProdottoID", how="left")

print(df_unito.head())

print(df_unito.memory_usage(deep=True).sum() / (1024**2))

colonne_categoria = ["Segmento", "Regione", "Categoria"]
for col in colonne_categoria:
    df_unito[col] = df_unito[col].astype("category")

df_unito["ClienteID"] = pd.to_numeric(df_unito["ClienteID"], downcast="integer")
df_unito["ProdottoID"] = pd.to_numeric(df_unito["ProdottoID"], downcast="integer")
df_unito["Quantità"] = pd.to_numeric(df_unito["Quantità"], downcast="integer")


print("la memoria ora usata (MB) è: ", df_unito.memory_usage(deep=True).sum()/(1024**2))

df_unito["ValoreTotale"] = (df_unito["Quantità"]*df_unito["PrezzoUnitario"])

Ordini_grandi = df_unito[df_unito["ValoreTotale"]>100]

clienti_vip= Ordini_grandi[["ClienteID","Nome","Segmento","Regione","ValoreTotale"]]

print("Lista clienti con ordini superiori a 100:\n",clienti_vip.sort_values(by="ValoreTotale",ascending=False))