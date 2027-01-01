# Punto_Venta

Punto de venta de abarrotes hecho con Django y SQLite.

## Ejecución (Git Bash en Windows)

```bash
python -m venv venv
source venv/Scripts/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Si se usa una base de datos nueva, crear el usuario y las marcas:

```bash
python manage.py createsuperuser
python manage.py shell -c "from tienda.models import Marca; [Marca.objects.get_or_create(nombre=n) for n in ['Coca-Cola','Sabritas','Gamesa','Jarritos']]"
```

Diagrama entidad-relación: [docs/diagrama_er.md](docs/diagrama_er.md)
