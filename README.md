# UASS Franchise Test

## Descripción
Módulo para gestionar la asignación automática de sedes en cascada para estudiantes.
## Funcionalidades
- Gestión de sedes
- Gestión de carreras
- Gestión de estudiantes
- Campo calculado de sede
- API JSON de estudiantes

## Instalación
1. Copiar módulo en custom-addons
2. Reiniciar Odoo
3. Actualizar Apps List
4. Instalar módulo

## Endpoint API

Ruta:
Ruta:
/uass/test/students

Método:
GET

Autenticación:
Public

## Ejemplo JSON

```json
[
  {
    "id": 1,
    "student_name": "Ivan Florentin",
    "course_name": "Ingeniería en Informática",
    "computed_franchise_name": "Sede Central"
  },
  {
    "id": 2,
    "student_name": "Prueba Tecnica",
    "course_name": "Ingeniería en Informática",
    "computed_franchise_name": "Sede San Lorenzo"
  }
]
```

## Estructura del módulo

uass_franchise_test/
│
├── models/
├── views/
├── controllers/
├── security/
├── __init__.py
└── __manifest__.py