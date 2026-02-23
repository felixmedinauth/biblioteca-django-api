from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from libros.models import Categoria, Autor, Libro, Prestamo
from datetime import datetime, timedelta
from django.utils import timezone


class Command(BaseCommand):
    help = 'Agrega datos de ejemplo a la base de datos'

    def handle(self, *args, **options):
        # Crear categorías
        self.stdout.write("Creando categorías...")
        categorias = {
            'ficcion': Categoria.objects.get_or_create(
                nombre='Ficción',
                defaults={'descripcion': 'Libros de ficción general'}
            )[0],
            'ciencia_ficcion': Categoria.objects.get_or_create(
                nombre='Ciencia Ficción',
                defaults={'descripcion': 'Libros de ciencia ficción'}
            )[0],
            'misterio': Categoria.objects.get_or_create(
                nombre='Misterio',
                defaults={'descripcion': 'Libros de misterio y suspenso'}
            )[0],
            'no_ficcion': Categoria.objects.get_or_create(
                nombre='No Ficción',
                defaults={'descripcion': 'Libros de no ficción'}
            )[0],
            'fantasia': Categoria.objects.get_or_create(
                nombre='Fantasía',
                defaults={'descripcion': 'Libros de fantasía'}
            )[0],
        }
        self.stdout.write(self.style.SUCCESS(f"✓ {len(categorias)} categorías creadas"))

        # Crear autores
        self.stdout.write("Creando autores...")
        autores = {
            'tolkien': Autor.objects.get_or_create(
                nombre='John Ronald Reuel',
                apellido='Tolkien',
                defaults={
                    'fecha_nacimiento': '1892-01-03',
                    'pais_origen': 'Reino Unido',
                    'biografia': 'Autor de El Señor de los Anillos'
                }
            )[0],
            'asimov': Autor.objects.get_or_create(
                nombre='Isaac',
                apellido='Asimov',
                defaults={
                    'fecha_nacimiento': '1920-01-02',
                    'pais_origen': 'Estados Unidos',
                    'biografia': 'Pionero de la ciencia ficción'
                }
            )[0],
            'christie': Autor.objects.get_or_create(
                nombre='Agatha',
                apellido='Christie',
                defaults={
                    'fecha_nacimiento': '1890-01-15',
                    'pais_origen': 'Reino Unido',
                    'biografia': 'Reina del misterio'
                }
            )[0],
            'borges': Autor.objects.get_or_create(
                nombre='Jorge Luis',
                apellido='Borges',
                defaults={
                    'fecha_nacimiento': '1899-08-24',
                    'pais_origen': 'Argentina',
                    'biografia': 'Escritor y poeta argentino'
                }
            )[0],
            'marquez': Autor.objects.get_or_create(
                nombre='Gabriel García',
                apellido='Márquez',
                defaults={
                    'fecha_nacimiento': '1927-03-06',
                    'pais_origen': 'Colombia',
                    'biografia': 'Autor de Cien años de soledad'
                }
            )[0],
        }
        self.stdout.write(self.style.SUCCESS(f"✓ {len(autores)} autores creados"))

        # Crear libros
        self.stdout.write("Creando libros...")
        libros = [
            {
                'titulo': 'El Señor de los Anillos: La Comunidad del Anillo',
                'subtitulo': 'Primera parte de la trilogía',
                'isbn': '9788445070017',
                'autor': autores['tolkien'],
                'categoria': categorias['fantasia'],
                'editorial': 'Minotauro',
                'fecha_publicacion': '1954-07-29',
                'paginas': 1178,
                'idioma': 'Español',
                'descripcion': 'Bilbo Bolsón descubre un anillo único que lo hace invisible. Su nieto Frodo debe llevarlo a Mordor para destruirlo.',
                'stock': 5,
                'precio': '25.99',
                'valoracion': 4.9,
            },
            {
                'titulo': 'Fundación',
                'subtitulo': '',
                'isbn': '9788445070024',
                'autor': autores['asimov'],
                'categoria': categorias['ciencia_ficcion'],
                'editorial': 'Minotauro',
                'fecha_publicacion': '1951-06-01',
                'paginas': 255,
                'idioma': 'Español',
                'descripcion': 'Historia de la caída y renacimiento de la civilización galáctica mediante la ciencia de la psicohistoria.',
                'stock': 3,
                'precio': '18.50',
                'valoracion': 4.7,
            },
            {
                'titulo': 'Asesinato en el Expreso de Oriente',
                'subtitulo': '',
                'isbn': '9788445070031',
                'autor': autores['christie'],
                'categoria': categorias['misterio'],
                'editorial': 'HarperCollins',
                'fecha_publicacion': '1934-01-01',
                'paginas': 256,
                'idioma': 'Español',
                'descripcion': 'Poirot debe resolver un asesinato en un tren atrapado en la nieve entre Estambul y París.',
                'stock': 4,
                'precio': '16.99',
                'valoracion': 4.8,
            },
            {
                'titulo': 'Ficciones',
                'subtitulo': 'Historias de Borges',
                'isbn': '9788445070048',
                'autor': autores['borges'],
                'categoria': categorias['ficcion'],
                'editorial': 'Alianza Editorial',
                'fecha_publicacion': '1944-12-01',
                'paginas': 180,
                'idioma': 'Español',
                'descripcion': 'Una colección de historias breves que juegan con la realidad y la ficción de formas extraordinarias.',
                'stock': 6,
                'precio': '14.95',
                'valoracion': 4.6,
            },
            {
                'titulo': 'Cien años de soledad',
                'subtitulo': '',
                'isbn': '9788445070055',
                'autor': autores['marquez'],
                'categoria': categorias['ficcion'],
                'editorial': 'Sudamericana',
                'fecha_publicacion': '1967-05-30',
                'paginas': 417,
                'idioma': 'Español',
                'descripcion': 'La épica multigeneracional de la familia Buendía en el pueblo ficticio de Macondo.',
                'stock': 7,
                'precio': '22.99',
                'valoracion': 4.9,
            },
            {
                'titulo': 'Yo, Robot',
                'subtitulo': '',
                'isbn': '9788445070062',
                'autor': autores['asimov'],
                'categoria': categorias['ciencia_ficcion'],
                'editorial': 'Minotauro',
                'fecha_publicacion': '1950-12-02',
                'paginas': 224,
                'idioma': 'Español',
                'descripcion': 'Colección de historias cortas sobre robots inteligentes y las Tres Leyes de la Robótica.',
                'stock': 2,
                'precio': '17.50',
                'valoracion': 4.5,
            },
            {
                'titulo': 'El Hobbit',
                'subtitulo': 'O la ida y la vuelta',
                'isbn': '9788445070079',
                'autor': autores['tolkien'],
                'categoria': categorias['fantasia'],
                'editorial': 'Minotauro',
                'fecha_publicacion': '1937-09-21',
                'paginas': 310,
                'idioma': 'Español',
                'descripcion': 'Las aventuras del hobbit Bilbo Bolsón en su búsqueda del tesoro del dragón Smaug.',
                'stock': 8,
                'precio': '19.99',
                'valoracion': 4.8,
            },
        ]

        for libro_data in libros:
            libro, created = Libro.objects.get_or_create(
                isbn=libro_data['isbn'],
                defaults=libro_data
            )
            if created:
                self.stdout.write(f"  ✓ Creado: {libro.titulo}")
            else:
                self.stdout.write(f"  ✓ Ya existe: {libro.titulo}")

        self.stdout.write(self.style.SUCCESS(f"✓ {len(libros)} libros procesados"))

        # Crear usuario de prueba
        self.stdout.write("Creando usuario de prueba...")
        user, created = User.objects.get_or_create(
            username='testuser',
            defaults={
                'email': 'test@example.com',
                'first_name': 'Test',
                'last_name': 'User',
            }
        )
        if created:
            user.set_password('testpassword123')
            user.save()
            self.stdout.write(self.style.SUCCESS("✓ Usuario de prueba creado: testuser / testpassword123"))
        else:
            self.stdout.write(self.style.SUCCESS("✓ Usuario de prueba ya existe"))

        # Crear un préstamo de ejemplo
        self.stdout.write("Creando préstamo de ejemplo...")
        if Prestamo.objects.count() == 0:
            libro_para_prestar = Libro.objects.first()
            if libro_para_prestar:
                prestamo = Prestamo.objects.create(
                    libro=libro_para_prestar,
                    usuario=user,
                    fecha_devolucion_esperada=timezone.now() + timedelta(days=14),
                    estado='activo',
                    notas='Préstamo de ejemplo'
                )
                self.stdout.write(self.style.SUCCESS(f"✓ Préstamo de ejemplo creado"))

        self.stdout.write(self.style.SUCCESS("\n✅ ¡Datos de ejemplo cargados exitosamente!"))
        self.stdout.write("\n" + "="*60)
        self.stdout.write("DATOS CARGADOS:")
        self.stdout.write(f"  • {Categoria.objects.count()} categorías")
        self.stdout.write(f"  • {Autor.objects.count()} autores")
        self.stdout.write(f"  • {Libro.objects.count()} libros")
        self.stdout.write(f"  • {Prestamo.objects.count()} préstamos")
        self.stdout.write(f"  • {User.objects.count()} usuarios")
        self.stdout.write("="*60)
