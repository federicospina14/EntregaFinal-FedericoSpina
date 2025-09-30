# BookBlog – Proyecto Final (Django)

Blog simple para compartir y debatir sobre **libros, revistas, cómics y mangas**.  
Hecho por **Federico Spina** como entrega final académica.

## Stack
- Python 3.11+  
- Django **5.2.6**  
- `django-ckeditor` para texto enriquecido (editor CKEditor 4)  
- Autenticación, perfiles (avatar opcional, bio, link, cumpleaños)  
- Modelo principal `Post` (pages) con título, subtítulo, contenido enriquecido, archivo adjunto y fecha

> **Nota:** CKEditor 4 muestra una advertencia en `manage.py check`. Es esperable para práctica local.

---

## Cómo correrlo en local

```bash
# 1) clonar
git clone https://github.com/tuusuario/bookblog.git
cd bookblog

# 2) crear y activar venv (Windows)
py -m venv .venv
.\.venv\Scripts\activate

# 3) instalar dependencias
pip install -r requirements.txt

# 4) migraciones y superusuario
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser

# 5) ejecutar
python manage.py runserver
