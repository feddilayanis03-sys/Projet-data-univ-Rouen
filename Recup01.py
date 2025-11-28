import requests
import pandas as pd

url = "https://data.metropole-rouen-normandie.fr/api/explore/v2.1/catalog/datasets/comptages-et-enquetes-sur-le-reseau-routier/records"

all_records = []
offset = 0
limit = 100


import pyfiglet

texte = "A  T  P  R "
texte2 = "F M E R "
ascii_art = pyfiglet.figlet_format(texte)
ascii_art2 = pyfiglet.figlet_format(texte2)
print(ascii_art)
print(ascii_art2)


annee_debut = input ('donner l\'année  de début d\'analyse : ')

annee_fin = input ('donner l\'année de la fin : ')

print(f" Téléchargement des données de {annee_debut} à {annee_fin} pour Rouen...")

while True:
    
    params = {
        "where": f"commune='Rouen' AND annee >= {annee_debut} AND annee <= {annee_fin}",
        "limit": limit,
        "offset": offset
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code != 200:
        print(f"Erreur {response.status_code} : {response.text}")
        break

    data = response.json()
    records = data.get("results", [])
    
    if not records:
        break
    
    all_records.extend(records)
    offset += limit
    print(f" {len(all_records)} enregistrements récupérés")

df = pd.DataFrame(all_records)

if df.empty:
    print("Aucun enregistrement trouvé pour cette période.")
    exit()

#  Que les comptages routiers automobiles
df_auto = df[df["type"].str.contains("routier|section|directionnel", case=False, na=False)]

#  Sauvegarde
output_file = f"comptages_automobiles_rouen_{annee_debut}_{annee_fin}.csv"
df_auto.to_csv(output_file, index=False, encoding="utf-8")

print(f"\n Téléchargement terminé : {len(df_auto)} lignes enregistrées dans '{output_file}'.")
