# elastictweets.py
# Script para indexar "tweets" en Elasticsearch
# Cumple con: índice = usuario, borrar antes de insertar, loop sobre tweets

from datetime import datetime
from elasticsearch import Elasticsearch
from elasticsearch.connection import RequestsHttpConnection
import hidden

# Cargar credenciales
secrets = hidden.elastic()

# Conexión a Elasticsearch
es = Elasticsearch(
    [secrets["host"]],
    http_auth=(secrets["user"], secrets["pass"]),
    url_prefix=secrets["prefix"],
    scheme=secrets["scheme"],
    port=secrets["port"],
    connection_class=RequestsHttpConnection,
)

# Nombre del índice = nombre de usuario
indexname = secrets["user"]
print(f"Usando índice: {indexname}")

# 1. Borrar índice si existe
es.indices.delete(index=indexname, ignore=[400, 404])
print("Índice eliminado.")

# 2. Crear índice nuevo
es.indices.create(index=indexname)
print("Índice creado.")

# 3. Lista de tweets (texto proporcionado)
tweets = [
    "that human minds are designed to solve For a computer the opposite is",
    "true reading and understanding text from a piece of paper is hard for a computer to do but counting the words and telling you how many times the most used word was used is very easy for the computer",
    "Our personal information analysis assistant quickly told us that the",
]

# 4. Loop para indexar tweets
for i, text in enumerate(tweets, start=1):
    doc = {
        "author": "thomas",          # puede ser cualquiera
        "type": "tweet",             # tipo de documento
        "text": text,                # el texto del tweet
        "timestamp": datetime.now().isoformat(),  # fecha actual
    }
    res = es.index(index=indexname, id=f"tweet{i}", document=doc)
    print(f"Tweet {i} insertado -> {res['result']}")

# 5. Refrescar índice
es.indices.refresh(index=indexname)
print("Índice refrescado.")
