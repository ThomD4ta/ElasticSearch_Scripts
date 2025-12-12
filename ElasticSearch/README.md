# 📚 Elasticsearch Book Loader

Este proyecto contiene un script en Python que descarga un libro desde **Project Gutenberg**, procesa su contenido párrafo por párrafo y lo indexa en **Elasticsearch**. Cada párrafo se almacena como un documento con una clave primaria única generada mediante **SHA256**.

---

## 🚀 Descripción

El script realiza los siguientes pasos:

1. **Descarga del texto**  
   Obtiene el contenido del libro desde la URL: https://www.pg4e.com/gutenberg/cache/epub/20203/pg20203.txt


2. **Conexión a Elasticsearch**  
Utiliza credenciales definidas en `hidden.py` para conectarse al servidor.

3. **Reinicio del índice**  
Elimina el índice existente (si lo hay) y crea uno nuevo con el nombre del usuario.

4. **Procesamiento del texto**  
- Lee el archivo línea por línea.  
- Agrupa líneas en párrafos.  
- Cada párrafo se convierte en un documento con los campos:
  - `offset`: número de párrafo.
  - `content`: texto del párrafo.

5. **Generación de clave primaria única**  
- Se calcula un **hash SHA256** del contenido del documento.  
- Este hash se usa como ID único en Elasticsearch.

6. **Indexación de documentos**  
- Cada párrafo se inserta en el índice.  
- Se imprime el progreso cada 100 párrafos.

7. **Refresco del índice**  
- Se fuerza la actualización del índice para que los documentos estén disponibles inmediatamente.

8. **Resumen final**  
- Muestra cuántos párrafos, líneas y caracteres fueron procesados.

---

## 📂 Archivos importantes

- **`elastictweets.py`** → Script principal de carga de texto.  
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
