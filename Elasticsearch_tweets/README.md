# 🐦 ElasticTweets

Este proyecto contiene un script en Python (`elastictweets.py`) que demuestra cómo usar **Elasticsearch** para crear un índice, insertar documentos tipo *tweet* y realizar búsquedas.  

---

## 🚀 Descripción

El script realiza los siguientes pasos:

1. **Conexión a Elasticsearch**  
   Utiliza credenciales definidas en `hidden.py` para conectarse al servidor.

2. **Reinicio del índice**  
   Elimina el índice existente (si lo hay) y crea uno nuevo con el nombre del usuario (`secrets["user"]`).

3. **Inserción de tweets**  
   Indexa una lista de textos (simulando tweets) como documentos en Elasticsearch.  
   Cada documento contiene:
   - `author`: autor del tweet (ejemplo: `"thomas"`).  
   - `type`: tipo de documento (`"tweet"`).  
   - `text`: contenido del tweet.  
   - `timestamp`: fecha y hora actual.

4. **Refresco del índice**  
   Fuerza la actualización del índice para que los documentos estén disponibles inmediatamente.

---

## 📂 Archivos importantes

- **`elastictweets.py`** → Script principal de demostración.  
- **`hidden.py`** → Archivo de configuración con credenciales privadas.  
  ```python
  ELASTICSEARCH = {
      "host": "www.pg4e.com",
      "user": "pg4e_xxxxx",
      "pass": "",
      "prefix": "elasticsearch",
      "scheme": "https",
      "port": 443
  }

  def elastic():
      return ELASTICSEARCH
