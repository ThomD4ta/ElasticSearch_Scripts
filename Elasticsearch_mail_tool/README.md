# 📧 ElasticMail Indexer

Este proyecto contiene dos scripts en Python que permiten descargar mensajes de correo desde un archivo público en la web y almacenarlos en un índice de **Elasticsearch** para análisis y búsqueda.

---

## 🚀 Descripción

- **elasticmail.py**  
  Script principal que:
  1. Se conecta a un servidor de Elasticsearch usando credenciales definidas en `hidden.py`.
  2. Elimina y recrea un índice con el nombre del usuario.
  3. Descarga al menos 100 mensajes desde [mbox.dr-chuck.net/sakai.devel](http://mbox.dr-chuck.net/sakai.devel/).
  4. Procesa cada mensaje:
     - Extrae cabeceras (`From`, `Date`, etc.).
     - Normaliza la dirección de correo del remitente.
     - Convierte la fecha a formato ISO usando `dateutil.parser` o el auxiliar `datecompat.py`.
     - Separa cabeceras y cuerpo.
     - Construye un documento JSON con `offset`, `sender`, `headers`, y `body`.
  5. Indexa cada documento en Elasticsearch.

- **datecompat.py**  
  Script auxiliar que asegura que las fechas de los correos se puedan interpretar incluso si `dateutil` falla.  
  Implementa una función `parsemaildate(md)` que prueba varios formatos comunes de fecha y devuelve un valor en formato ISO (`YYYY-MM-DDTHH:MM:SS+TZ`).

---

## 📂 Archivos importantes

- `elasticmail.py` → Script principal para indexar correos.
- `datecompat.py` → Auxiliar para parsear fechas.
- `hidden.py` → Archivo de configuración con credenciales.  
  Ejemplo:
  ```python
  import os

  ELASTICSEARCH = {
      "host": os.getenv("ES_HOST", "www.pg4e.com"),
      "user": os.getenv("ES_USER", "pg4e_xxxxx"),
      "pass": os.getenv("ES_PASS", ""),
      "prefix": os.getenv("ES_PREFIX", "elasticsearch"),
      "scheme": os.getenv("ES_SCHEME", "https"),
      "port": int(os.getenv("ES_PORT", 443)),
      "account": os.getenv("ES_ACCOUNT", "pg4e_xxxxx")
  }

  def elastic():
      return ELASTICSEARCH
