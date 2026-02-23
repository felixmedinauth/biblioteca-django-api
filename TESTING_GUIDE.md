# Guía de Pruebas - API Biblioteca - Postman

## Datos de Ejemplo Cargados ✅

Se han cargado automáticamente datos de ejemplo en la base de datos ejecutando:
```bash
python manage.py seed_data
```

### Datos disponibles:
- **5 Categorías**: Ficción, Ciencia Ficción, Misterio, No Ficción, Fantasía
- **5 Autores**: Tolkien, Asimov, Agatha Christie, Borges, García Márquez
- **7 Libros**: Con información completa incluyendo ISBN, precio, valoración
- **1 Usuario de Prueba**: `testuser` / `testpassword123`
- **1 Préstamo de Ejemplo**

---

## 🔐 Autenticación

### Obtener Token JWT

**Endpoint:**
```
POST http://localhost:8000/api/token/
```

**Body (JSON):**
```json
{
  "username": "testuser",
  "password": "testpassword123"
}
```

**Respuesta:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Usar el token en requests posteriores:**
```
Authorization: Bearer <access_token>
```

---

## 📚 Endpoints de Libros

### 1. Listar todos los libros
```
GET http://localhost:8000/api/libros/
```

**Parámetros opcionales:**
- `?search=Señor` - Buscar por título
- `?categoria=1` - Filtrar por categoría
- `?estado=disponible` - Filtrar por estado
- `?ordering=-precio` - Ordenar por precio descendente

**Respuesta esperada:**
```json
{
  "count": 7,
  "next": null,
  "previous": null,
  "results": [
    {
      "id": 1,
      "titulo": "El Señor de los Anillos: La Comunidad del Anillo",
      "subtitulo": "Primera parte de la trilogía",
      "isbn": "9788445070017",
      "autor": 1,
      "autor_nombre": "John Ronald Reuel Tolkien",
      "categoria": 5,
      "categoria_nombre": "Fantasía",
      "editorial": "Minotauro",
      "fecha_publicacion": "1954-07-29",
      "paginas": 1178,
      "idioma": "Español",
      "descripcion": "Bilbo Bolsón descubre un anillo único que lo hace invisible...",
      "imagen_portada": "",
      "stock": 5,
      "estado": "disponible",
      "esta_disponible": true,
      "precio": "25.99",
      "valoracion": 4.9,
      "activo": true,
      "fecha_creacion": "2026-02-23T10:00:00Z",
      "fecha_actualizacion": "2026-02-23T10:00:00Z"
    }
  ]
}
```

### 2. Ver detalle de un libro
```
GET http://localhost:8000/api/libros/1/
```

### 3. Libros disponibles (endpoint personalizado)
```
GET http://localhost:8000/api/libros/disponibles/
```

### 4. Crear un nuevo libro (requiere autenticación)
```
POST http://localhost:8000/api/libros/
```

**Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Body:**
```json
{
  "titulo": "El Quijote",
  "subtitulo": "De la Mancha",
  "isbn": "9788445070086",
  "autor": 1,
  "categoria": 1,
  "editorial": "Alianza Editorial",
  "fecha_publicacion": "1605-01-16",
  "paginas": 1072,
  "idioma": "Español",
  "descripcion": "Las aventuras de un hidalgo que pierde la cordura leyendo libros de caballerías",
  "stock": 5,
  "estado": "disponible",
  "precio": "29.99",
  "valoracion": 4.8
}
```

### 5. Actualizar stock de un libro
```
POST http://localhost:8000/api/libros/1/actualizar_stock/
```

**Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Body:**
```json
{
  "cantidad": 3
}
```

Nota: La cantidad puede ser negativa para restar stock.

---

## 👤 Endpoints de Autores

### 1. Listar todos los autores
```
GET http://localhost:8000/api/autores/
```

### 2. Ver detalle de un autor
```
GET http://localhost:8000/api/autores/1/
```

### 3. Ver libros de un autor (endpoint personalizado)
```
GET http://localhost:8000/api/autores/1/libros/
```

### 4. Crear un nuevo autor (requiere autenticación)
```
POST http://localhost:8000/api/autores/
```

**Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Body:**
```json
{
  "nombre": "Miguel",
  "apellido": "de Cervantes",
  "fecha_nacimiento": "1547-09-29",
  "pais_origen": "España",
  "biografia": "Escritor español del Siglo de Oro",
  "foto": "https://example.com/foto.jpg"
}
```

---

## 📖 Endpoints de Categorías

### 1. Listar todas las categorías
```
GET http://localhost:8000/api/categorias/
```

### 2. Ver detalle de una categoría
```
GET http://localhost:8000/api/categorias/1/
```

### 3. Crear una nueva categoría (requiere autenticación)
```
POST http://localhost:8000/api/categorias/
```

**Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Body:**
```json
{
  "nombre": "Romance",
  "descripcion": "Libros de romance y amor",
  "activo": true
}
```

---

## 📋 Endpoints de Préstamos

### 1. Listar todos los préstamos
```
GET http://localhost:8000/api/prestamos/
```

### 2. Ver detalle de un préstamo
```
GET http://localhost:8000/api/prestamos/1/
```

### 3. Crear un nuevo préstamo (requiere autenticación)
```
POST http://localhost:8000/api/prestamos/
```

**Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Body:**
```json
{
  "libro": 2,
  "usuario": 1,
  "notas": "Préstamo para lectura personal"
}
```

### 4. Devolver un libro (actualizar préstamo)
```
PUT http://localhost:8000/api/prestamos/1/
```

**Headers:**
```
Authorization: Bearer <access_token>
Content-Type: application/json
```

**Body:**
```json
{
  "fecha_devolucion_real": "2026-03-10",
  "estado": "entregado"
}
```

---

## 🔍 Ejemplos de Búsqueda y Filtrado

### Buscar libros por título
```
GET http://localhost:8000/api/libros/?search=Señor
```

### Filtrar libros disponibles por categoría
```
GET http://localhost:8000/api/libros/?categoria=5&estado=disponible
```

### Buscar autores por país
```
GET http://localhost:8000/api/autores/?pais_origen=España
```

### Ordenar libros por precio descendente
```
GET http://localhost:8000/api/libros/?ordering=-precio
```

---

## ✅ Checklist para Probar

- [ ] Obtener token JWT
- [ ] Listar todos los libros
- [ ] Buscar un libro específico
- [ ] Ver detalle de un libro
- [ ] Ver libros disponibles
- [ ] Listar autores
- [ ] Ver libros de un autor
- [ ] Listar categorías
- [ ] Listar préstamos
- [ ] Crear un nuevo libro (con token)
- [ ] Crear un nuevo autor (con token)
- [ ] Crear un nuevo préstamo (con token)
- [ ] Actualizar stock de un libro

---

## 🚀 Comandos Útiles

### Cargar datos de ejemplo nuevamente
```bash
python manage.py seed_data
```

### Limpiar datos (eliminar todo)
```bash
python manage.py flush
```

### Ver la base de datos en Django Admin
```
http://localhost:8000/admin/
Usuario: admin
Contraseña: (Crear con: python manage.py createsuperuser)
```

### Ejecutar servidor de desarrollo
```bash
python manage.py runserver
```

---

**Última actualización:** February 23, 2026
