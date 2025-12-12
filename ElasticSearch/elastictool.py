from elasticsearch import Elasticsearch
from elasticsearch.connection import RequestsHttpConnection
import requests
import time
import hidden
import uuid
import json
import hashlib

# URL del libro
BOOK_URL = "https://www.pg4e.com/gutenberg/cache/epub/20203/pg20203.txt"

# Descargar el texto
print(f"Downloading text from {BOOK_URL} ...")
r = requests.get(BOOK_URL, timeout=30)
r.raise_for_status()
text = r.text
print("Downloaded", len(text), "characters.")

# Cargar secretos desde hidden.py
secrets = hidden.elastic()

# Conexión a Elasticsearch
es = Elasticsearch(
    [secrets['host']],
    http_auth=(secrets['user'], secrets['pass']),
    url_prefix=secrets['prefix'],
    scheme=secrets['scheme'],
    port=secrets['port'],
    connection_class=RequestsHttpConnection,
)

# Usar el usuario como nombre de índice
indexname = secrets['user']

# Reiniciar índice
res = es.indices.delete(index=indexname, ignore=[400, 404])
print("Dropped index", indexname)
res = es.indices.create(index=indexname)
print("Created index", indexname)

# Variables de control
para = ''
chars = 0
count = 0
pcount = 0

# Procesar texto línea por línea
for line in text.splitlines():
    count += 1
    line = line.strip()
    chars += len(line)

    if line == '' and para == '':
        continue
    if line == '':
        pcount += 1
        doc = {
            'offset': pcount,
            'content': para
        }

        # Generar clave primaria única (SHA256 del contenido)
        m = hashlib.sha256()
        m.update(json.dumps(doc).encode())
        pkey = m.hexdigest()

        es.index(index=indexname, id=pkey, body=doc)
        print('Added document', pkey)

        if pcount % 100 == 0:
            print(pcount, 'loaded...')
            time.sleep(1)

        para = ''
        continue

    para += ' ' + line

# Refrescar índice
res = es.indices.refresh(index=indexname)
print("Index refreshed", indexname)

print('Loaded', pcount, 'paragraphs,', count, 'lines,', chars, 'characters')
