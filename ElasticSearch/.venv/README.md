# Proyecto PG4E - Elasticsearch Simplificado

Este repositorio contiene un script en Python (`elastictool.py`) que:

- Descarga un libro desde [PG4E Gutenberg](https://www.pg4e.com/gutenberg/cache/epub/20203/pg20203.txt).
- Divide el texto en párrafos.
- Indexa cada párrafo en **Elasticsearch** usando un ID único (SHA256 del contenido).
- Refresca el índice y muestra estadísticas de carga.

---

## 🚀 Requisitos

- Python 3.10 o 3.11 (Python 3.12 genera errores con `collections.Mapping`).
- Librería `elasticsearch-py` versión **7.10.0** (compatible con PG4E).
- Archivo `hidden.py` con credenciales de conexión.

Ejemplo de `hidden.py`:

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
