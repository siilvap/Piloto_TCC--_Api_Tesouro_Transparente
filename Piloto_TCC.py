import requests
import pandas as pd

url = "https://apidatalake.tesouro.gov.br/ords/siconfi/tt/msc_controle"

params = {
    "id_ente": 3550308,
    "an_referencia": 2025,
    "me_referencia": 8,
    "co_tipo_matriz": "MSCC",
    "classe_conta": 8,
    "id_tv": "period_change",
    "limit": 100
}

response = requests.get(url, params=params)

print("Status:", response.status_code)
print(response.url)

data = response.json()

print("Total registros:", data["count"])

df = pd.DataFrame(data["items"])