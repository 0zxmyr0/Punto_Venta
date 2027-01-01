# Diagrama entidad-relación

```mermaid
erDiagram
    MARCA ||--o{ PRODUCTO : tiene
    PRODUCTO ||--o{ VENTA : "se vende en"
    AUTH_USER ||--o{ VENTA : registra
    MARCA {
        int id PK
        string nombre
    }
    PRODUCTO {
        int id PK
        string nombre
        string descripcion
        int marca_id FK
        decimal precio
        string imagen
    }
    VENTA {
        int id PK
        int producto_id FK
        int usuario_id FK
        decimal precio
        datetime fecha
    }
    AUTH_USER {
        int id PK
        string username
        string password
    }
```
