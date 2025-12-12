import requests
import re
import hidden
import datecompat
import time
import json

import dateutil.parser as parser  # Si falla, se usa datecompat

from elasticsearch import Elasticsearch
from elasticsearch.connection import RequestsHttpConnection

# Función para parsear fechas con fallback
def parsemaildate(md):
    try:
        pdate = parser.parse(md)
        return pdate.isoformat()
    except:
        return datecompat.parsemaildate(md)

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

indexname = secrets["user"]

# Reiniciar índice
es.indices.delete(index=indexname, ignore=[400, 404])
es.indices.create(index=indexname)

print(f"Índice {indexname} reiniciado.")

# Base URL de los correos
baseurl = "http://mbox.dr-chuck.net/sakai.devel/"

count = 0
fail = 0
start = 0
target = 100  # mínimo de mensajes

while count < target:
    start += 1
    url = baseurl + str(start) + "/" + str(start + 1)

    try:
        response = requests.get(url, timeout=30)
        text = response.text
        status = response.status_code
        if status != 200:
            print("Error code=", status, url)
            break
    except Exception as e:
        print("Error al obtener", url, e)
        fail += 1
        if fail > 5:
            break
        continue

    if not text.startswith("From "):
        print("Formato inválido en", url)
        fail += 1
        if fail > 5:
            break
        continue

    pos = text.find("\n\n")
    if pos > 0:
        hdr = text[:pos]
        body = text[pos + 2 :]
    else:
        print("No se pudo separar cabeceras y cuerpo")
        fail += 1
        if fail > 5:
            break
        continue

    # Extraer remitente
    email = None
    x = re.findall(r"\nFrom: .* <(\S+@\S+)>\n", hdr)
    if len(x) == 1:
        email = x[0].strip().lower()
    else:
        x = re.findall(r"\nFrom: (\S+@\S+)\n", hdr)
        if len(x) == 1:
            email = x[0].strip().lower()

    # Extraer fecha
    sent_at = None
    y = re.findall(r"\nDate: .*, (.*)\n", hdr)
    if len(y) == 1:
        tdate = y[0][:26]
        sent_at = parsemaildate(tdate)

    # Convertir cabeceras a diccionario
    hdrdict = {}
    for line in hdr.split("\n"):
        y = re.findall(r"([^ :]*): (.*)$", line)
        if len(y) == 1:
            key, value = y[0]
            hdrdict[key.lower()] = value.lower()

    hdrdict["date"] = sent_at

    # Crear documento
    doc = {
        "offset": start,
        "sender": email,
        "headers": hdrdict,
        "body": body,
    }

    es.index(index=indexname, id=str(start), body=doc)
    count += 1
    print(f"Mensaje {start} indexado: {email}, {sent_at}")

    if count % 20 == 0:
        time.sleep(1)

print(f"✅ Se indexaron {count} mensajes en {indexname}")
