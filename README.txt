Requisitos previos

Python 3.12

pip

Git

Postman

Editor de código

Instalación y creación del proyecto

Abre una terminal en la carpeta donde quieras crear el proyecto y ejecuta:

.\env\Scripts\activate.bat

# Actualizar pip e instalar Django (4.x)
python -m pip install --upgrade pip
pip install "django>=4.0,<5.0"


# Crear proyecto y app
django-admin startproject mi_tienda
cd mi_tienda
python manage.py startapp productos

Configuración de settings.py

En mi_tienda/settings.py:

Añade la app productos en INSTALLED_APPS:

INSTALLED_APPS = [
# apps django...
'django.contrib.staticfiles',
'productos',
]

Para tener una carpeta global de plantillas, TEMPLATES debe contener:

TEMPLATES = [
{
# ...
'DIRS': [ BASE_DIR / 'templates' ],
# ...
}
]

Crea o reemplaza productos/models.py con lo siguiente:

from django.db import models
from django.urls import reverse


class Producto(models.Model):
nombre = models.CharField(max_length=200)
descripcion = models.TextField(blank=True)
precio = models.DecimalField(max_digits=10, decimal_places=2)
stock = models.IntegerField()


created_at = models.DateTimeField(auto_now_add=True)
updated_at = models.DateTimeField(auto_now=True)


def __str__(self):
return self.nombre


def get_absolute_url(self):
return reverse('productos:producto_detail', args=[str(self.pk)])

Registrar en el admin (productos/admin.py):

from django.contrib import admin
from .models import Producto


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
list_display = ('id','nombre','precio','stock','updated_at')
search_fields = ('nombre',)

Aplicar migraciones (CMD):

python manage.py makemigrations productos
python manage.py migrate

Coloca en archivo productos/views.py:

from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Producto


class ProductoListView(ListView):
model = Producto
template_name = "productos/producto_list.html"
context_object_name = "productos"


class ProductoDetailView(DetailView):
model = Producto
template_name = "productos/producto_detail.html"
context_object_name = "producto"


class ProductoCreateView(CreateView):
model = Producto
template_name = "productos/producto_form.html"
fields = ['nombre', 'descripcion', 'precio', 'stock']


class ProductoUpdateView(UpdateView):
model = Producto
template_name = "productos/producto_form.html"
fields = ['nombre', 'descripcion', 'precio', 'stock']


class ProductoDeleteView(DeleteView):
model = Producto
template_name = "productos/producto_confirm_delete.html"
success_url = reverse_lazy('productos:producto_list')

URLs de la app y del proyecto

productos/urls.py:

from django.urls import path
from . import views


app_name = 'productos'


urlpatterns = [
path('', views.ProductoListView.as_view(), name='producto_list'),
path('create/', views.ProductoCreateView.as_view(), name='producto_create'),
path('<int:pk>/', views.ProductoDetailView.as_view(), name='producto_detail'),
path('<int:pk>/edit/', views.ProductoUpdateView.as_view(), name='producto_update'),
path('<int:pk>/delete/', views.ProductoDeleteView.as_view(), name='producto_delete'),
]

mi_tienda/urls.py (archivo del proyecto):

from django.contrib import admin
from django.urls import path, include


urlpatterns = [
path('admin/', admin.site.urls),
path('productos/', include('productos.urls', namespace='productos')),
# opcional: ruta raíz que redirige a /productos/:
# from django.views.generic import RedirectView
# path('', RedirectView.as_view(url='/productos/')),
]

Coloca estas plantillas en productos/templates/productos/

producto_list.html:

{% load static %}
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <title>Productos Registrados</title>
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <style>
    * 
    { 
    margin: 0; 
    padding: 0; 
    box-sizing: border-box; 
    }
    
    body 
    {
      font-family: Arial, sans-serif;
      background: #f5f6f8;
      color: #222;
      min-height: 100vh;
      padding: 28px 16px;
    }

    .pagina 
    {
      max-width: 920px;
      margin: 0 auto;
    }

    .area-titulo 
    {
      text-align: center;
      margin-bottom: 18px;
    }
    
    .area-titulo h1 
	{
      font-size: 28px;
      color: #333;
      margin-bottom: 10px;
    }
	
    .btn-crear 
	{
      display: inline-block;
      background: #4CAF50;
      color: #fff;
      padding: 8px 14px;
      text-decoration: none;
      border-radius: 6px;
      font-weight: bold;
      font-size: 0.95rem;
    }
    
    .btn-crear:hover 
    { 
    opacity: 0.95; 
    }

    .lista-contenedor 
    {
      display: flex;
      justify-content: center;
      align-items: flex-start;
      padding: 8px;
    }

    .contenedor-tabla
    {
      width: 100%;
      max-width: 800px;
      background: #fff;
      border-radius: 8px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.06);
      overflow: auto;
    }

    table 
    {
      width: 100%;
      border-collapse: collapse;
      min-width: 520px;
    }

    thead 
    {
      background: #f0f4f6;
    }
    
    th, td 
    {
      padding: 12px 16px;
      text-align: center;
      border-bottom: 1px solid #eef0f2;
      font-size: 0.95rem;
    }
    
    th 
    {
      font-weight: 700;
      color: #333;
    }
    
    tbody tr:hover 
    {
      background: #fbfffb;
    }

    .sin-datos 
    {
      padding: 30px;
      text-align: center;
      color: #666;
    }

    .acciones 
    {
      text-align: center;
      white-space: nowrap;
    }
    
    .acciones a 
	{
      color: #4CAF50;
      text-decoration: none;
      margin: 0 6px;
      font-weight: 600;
    }
	
    .acciones a:hover 
	{ 
	text-decoration: underline; 
	}

    @media (max-width: 700px) 
	{
      .area-titulo h1 
	  { 
	  font-size: 22px; 
	  }
	  
      th, td 
	  { 
	  padding: 10px 12px; 
	  font-size: 0.92rem; 
	  }
	  
      table 
	  { 
	  min-width: 480px; 
	  }
    }
  </style>
</head>
<body>
  <div class="pagina">
    <div class="area-titulo">
      <h1>Productos Registrados</h1>
      <a class="btn-crear" href="{% url 'productos:producto_create' %}">Registrar producto</a>
    </div>

    <div class="lista-contenedor">
      {% if productos %}
        <div class="contenedor-tabla" role="region" aria-label="Tabla de productos registrados">
          <table>
            <thead>
              <tr>
                <th>Nombre</th>
                <th>Precio</th>
                <th>Stock</th>
                <th>Acciones</th>
              </tr>
            </thead>
            <tbody>
              {% for p in productos %}
                <tr>
                  <td>{{ p.nombre }}</td>
                  <td>{{ p.precio }}</td>
                  <td>{{ p.stock }}</td>
                  <td class="acciones">
                    <a href="{% url 'productos:producto_detail' p.pk %}">Ver detalles</a>
                    <a href="{% url 'productos:producto_update' p.pk %}">Editar</a>
                    <a href="{% url 'productos:producto_delete' p.pk %}">Eliminar</a>
                  </td>
                </tr>
              {% endfor %}
            </tbody>
          </table>
        </div>
      {% else %}
        <div class="sin-datos" style="max-width:720px;">
          <p>No hay productos registrados aún.</p>
          <p style="margin-top:12px;"><a class="btn-crear" href="{% url 'productos:producto_create' %}">Registrar el primer producto</a></p>
        </div>
      {% endif %}
    </div>
  </div>
</body>
</html>

producto_detail.html:

{% load static %}
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Detalle - {{ producto.nombre }}</title>
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <style>
    * 
	{ 
	margin: 0; 
	padding: 0; 
	box-sizing: border-box; 
	}
	
    body 
	{
      font-family: Arial, sans-serif;
      background: #f5f6f8;
      color: #222;
      padding: 28px 16px;
      min-height: 100vh;
    }

    .pagina 
	{ 
	max-width: 920px; 
	margin: 0 auto; 
	}

    .area-titulo 
	{ 
	text-align: center; 
	margin-bottom: 18px; 
	}
	
    .area-titulo h1 
	{ 
	font-size: 26px; 
	color: #333; 
	margin-bottom: 6px; 
	}
	
    .meta 
	{ 
	color: #666; 
	font-size: 0.95rem; 
	}

    .contenedor-detalle 
	{ display: flex; 
	justify-content: center; 
	padding: 8px; 
	}
	
    .tarjeta-detalle 
	{
      width: 100%;
      max-width: 880px;
      background: #fff;
      border-radius: 8px;
      box-shadow: 0 2px 8px rgba(0,0,0,0.06);
      padding: 24px;
      display: block;
    }

    .detalles 
	{ 
	min-width: 0; 
	}

    .fila-detalle 
	{
      margin-bottom: 14px;
      display: flex;
      gap: 12px;
      align-items: baseline;
      justify-content: flex-start;
      flex-wrap: wrap;
    }

    .fila-detalle--enlinea 
	{
      align-items: flex-start;
      flex-wrap: wrap;
    }
	
    .fila-detalle--enlinea .etiqueta-detalle 
	{
      flex: 0 0 auto;
      min-width: auto;
      width: auto;
      margin-right: 8px;
    }
	
    .fila-detalle--enlinea .valor-detalle 
	{
      flex: 1 1 auto;
      min-width: 0;
      text-align: left;
    }

    .etiqueta-detalle 
	{
      font-weight: 700;
      color: #333;
      min-width: 110px;
      flex: 0 0 110px;
    }
	
    .valor-detalle 
	{ 
	color: #222; 
	flex: 1 1 auto; 
	}

    .descripcion 
	{
      margin-top: 0;
      line-height: 1.6;
      color: #333;
      white-space: pre-wrap;
      overflow-wrap: anywhere;
      word-break: break-word;
      display: inline-block;
      max-width: 100%;
    }

    .acciones 
	{
      margin-top: 18px;
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      justify-content: flex-end;
    }
	
    .boton 
	{
      padding: 8px 14px;
      border-radius: 6px;
      text-decoration: none;
      font-weight: 700;
      font-size: 0.95rem;
      display: inline-block;
      transition: background-color 180ms ease, color 180ms ease, border-color 180ms ease;
      cursor: pointer;
      box-sizing: border-box;
    }
	
    .boton:focus-visible 
	{
      outline: 3px solid rgba(21,156,228,0.35);
      outline-offset: 2px;
      border-radius: 6px;
    }

    .boton-editar 
	{ background: #4CAF50; 
	color: #fff; 
	border: 0; 
	}
	
    .boton-editar:hover 
	{ 
	background: #3e8e41; 
	color: #fff; 
	}

    .boton-eliminar 
	{ 
	background: #fff; 
	color: #d32f2f; 
	border: 1px solid #f1c0c0; 
	}
	
    .boton-eliminar:hover 
	{ 
	background: #fff0f0; 
	color: #b71c1c; 
	border-color: #f0a8a8; 
	}

    .boton-volver 
	{ 
	background: #e0e0e0; 
	color: #222; 
	border: 1px solid #ccc; 
	}
	
    .boton-volver:hover 
	{ 
	background: #d3d3d3; 
	color: #111; 
	border-color: #bfbfbf; 
	}

    @media (max-width: 720px) 
	{
      .tarjeta-detalle 
	  { 
	  padding: 16px; 
	  text-align: left; 
	  }
	  
      .etiqueta-detalle 
	  { 
	  flex-basis: 100%; 
	  min-width: auto; 
	  margin-bottom: 6px; 
	  }
	  
      .fila-detalle 
	  { 
	  flex-direction: column; 
	  align-items: flex-start; 
	  }
	  
      .fila-detalle--enlinea 
	  { 
	  flex-direction: column; 
	  align-items: flex-start; 
	  gap: 6px; 
	  }
	  
      .acciones 
	  { 
	  justify-content: center; 
	  }
    }
  </style>
</head>
<body>
  <div class="pagina">
    <div class="area-titulo">
      <h1 id="producto-title">{{ producto.nombre }}</h1>
      <div class="meta">
        Creado: {{ producto.created_at|default_if_none:"-" }} &nbsp; • &nbsp;
        Actualizado: {{ producto.updated_at|default_if_none:"-" }}
      </div>
    </div>

    <div class="contenedor-detalle">
      <article class="tarjeta-detalle" role="article" aria-labelledby="producto-title">
        <div class="detalles">
          <div class="fila-detalle">
            <div class="etiqueta-detalle">Precio:</div>
            <div class="valor-detalle">{{ producto.precio }}</div>
          </div>

          <div class="fila-detalle">
            <div class="etiqueta-detalle">Stock:</div>
            <div class="valor-detalle">{{ producto.stock }}</div>
          </div>

          <div class="fila-detalle fila-detalle--enlinea">
            <div class="etiqueta-detalle">Descripción:</div>
            <div class="valor-detalle">
              <span class="descripcion">{{ producto.descripcion|default:"(sin descripción)"|linebreaksbr }}</span>
            </div>
          </div>

          <div class="acciones" role="group" aria-label="Acciones del producto">
            <a class="boton boton-editar" href="{% url 'productos:producto_update' producto.pk %}">Editar</a>
            <a class="boton boton-eliminar" href="{% url 'productos:producto_delete' producto.pk %}">Eliminar</a>
            <a class="boton boton-volver" href="{% url 'productos:producto_list' %}">Volver a la lista</a>
          </div>
        </div>
      </article>
    </div>
  </div>
</body>
</html>

producto_form.html:

{% load static %}
<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>{% if form.instance.pk %}Editar{% else %}Crear{% endif %} producto</title>
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <style>
    * 
	{ 
	margin: 0; 
	padding: 0; 
	box-sizing: border-box; 
	}
	
    body 
	{
      font-family: Arial, sans-serif;
      background: #f5f6f8;
      color: #222;
      padding: 24px;
    }

    .contenedor 
	{ 
	max-width: 800px; 
	margin: 0 auto; 
	}

    .barra-superior 
	{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 20px;
    }
	
    .barra-superior h1 
	{ 
	font-size: 26px; 
	color: #333; 
	}
	
    .boton-volver 
	{
      background: #e0e0e0;
      color: #222;
      padding: 8px 12px;
      text-decoration: none;
      border-radius: 6px;
      font-weight: 600;
      border: 1px solid #ccc;
    }
	
    .boton-volver:hover 
	{ 
	opacity: 0.95; 
	}

    .tarjeta-formulario 
	{
      background: #fff;
      padding: 20px;
      border-radius: 8px;
      box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }

    .fila-formulario 
	{ 
	display: flex; 
	gap: 16px; 
	flex-wrap: wrap; 
	}
	
    .grupo-formulario 
	{
      margin-bottom: 14px;
      width: 100%;
    }
	
    .grupo-formulario.mitad 
	{ 
	width: calc(50% - 8px); 
	min-width: 180px; 
	}

    label 
	{
      display: block;
      margin-bottom: 6px;
      font-weight: 700;
      color: #333;
      font-size: 0.95rem;
    }

    input[type="text"], input[type="number"], input[type="file"], textarea, select 
	{
      width: 100%;
      padding: 10px;
      border: 1px solid #ccc;
      border-radius: 6px;
      font-size: 1rem;
      background: #fff;
    }

    textarea 
	{ 
	min-height: 120px; 
	resize: vertical; 
	}

    .errores 
	{ 
	color: #b00020; 
	margin-top: 6px; 
	font-size: 0.95rem; 
	}

    .acciones-formulario 
	{
      display: flex;
      gap: 12px;
      margin-top: 10px;
      align-items: center;
    }

    .boton-enviar 
	{
      background: #4CAF50;
      color: #fff;
      padding: 10px 16px;
      border-radius: 6px;
      border: 0;
      font-weight: 700;
      cursor: pointer;
    }
	
    .boton-enviar:hover 
	{ 
	opacity: 0.95; 
	}

    .boton-cancelar 
	{
      background: transparent;
      color: #4CAF50;
      padding: 8px 12px;
      text-decoration: none;
      border-radius: 6px;
      border: 1px solid transparent;
      font-weight: 700;
    }
	
    .boton-cancelar:hover 
	{ 
	text-decoration: underline; 
	}

    @media (max-width: 600px) 
	{
      .grupo-formulario.mitad 
	  { 
	  width: 100%; 
	  }
      .barra-superior 
	  { 
	  flex-direction: column; 
	  gap: 12px; 
	  align-items: flex-start; 
	  }
    }
  </style>
</head>
<body>
  <div class="contenedor">
    <div class="barra-superior">
      <h1>{% if form.instance.pk %}Editar{% else %}Crear{% endif %} producto</h1>
      <a class="boton-volver" href="{% url 'productos:producto_list' %}">Volver a la lista</a>
    </div>

    <div class="tarjeta-formulario">
      <form method="post" enctype="multipart/form-data" novalidate>
        {% csrf_token %}

        {% if form.non_field_errors %}
          <div class="errores">{{ form.non_field_errors }}</div>
        {% endif %}

        <div class="fila-formulario">
          {% for field in form %}
            {% if field.is_hidden %}
              {{ field }}
            {% else %}
              {% with field_name=field.name %}
                {% if field_name == "precio" or field_name == "stock" %}
                  <div class="grupo-formulario mitad">
                {% else %}
                  <div class="grupo-formulario">
                {% endif %}
              {% endwith %}

                <label for="{{ field.id_for_label }}">
                  {{ field.label }}{% if field.field.required %} *{% endif %}
                </label>

              {{ field }}

                {% if field.help_text %}
                  <small style="display:block;margin-top:6px;color:#666;font-size:0.9rem;">{{ field.help_text }}</small>
                {% endif %}

                {% if field.errors %}
                  <div class="errores">
                    {% for err in field.errors %}
                      <div class="error-campo">{{ err }}</div>
                    {% endfor %}
                  </div>
                {% endif %}
              </div>
            {% endif %}
          {% endfor %}
        </div>

        <div class="acciones-formulario">
          <button type="submit" class="boton-enviar">Guardar</button>
          <a class="boton-cancelar" href="{% url 'productos:producto_list' %}">Cancelar</a>
        </div>
      </form>
    </div>
  </div>

  <script>
    (function () {
      'use strict';

      var exactMap = {
        "this field is required.": "Este campo es obligatorio.",
        "enter a valid number.": "Introduce un número válido.",
        "enter a whole number.": "Introduce un número entero válido.",
        "enter a valid email address.": "Introduce una dirección de correo electrónico válida.",
        "enter a valid url.": "Introduce una URL válida.",
        "enter a valid value.": "Introduce un valor válido.",
        "select a valid choice.": "Selecciona una opción válida."
      };

      var regexMap = [
        {
          re: /^ensure this value has at most (\d+) characters \(it has (\d+)\)\.?$/i,
          repl: function (m) { return "Asegúrate de que este valor tenga como máximo " + m[1] + " caracteres (tiene " + m[2] + ")."; }
        },
        {
          re: /^ensure this value has at least (\d+) characters \(it has (\d+)\)\.?$/i,
          repl: function (m) { return "Asegúrate de que este valor tenga al menos " + m[1] + " caracteres (tiene " + m[2] + ")."; }
        },
        {
          re: /^ensure this value is greater than or equal to ([\d\.-]+)\.?$/i,
          repl: function (m) { return "Asegúrate de que este valor sea mayor o igual que " + m[1] + "."; }
        },
        {
          re: /^ensure this value is less than or equal to ([\d\.-]+)\.?$/i,
          repl: function (m) { return "Asegúrate de que este valor sea menor o igual que " + m[1] + "."; }
        },
        {
          re: /^file "?.+"? is larger than the maximum file size.?$/i,
          repl: function () { return "El archivo es más grande que el tamaño máximo permitido."; }
        },
        {
          re: /^upload a valid image\.?$/i,
          repl: function () { return "Sube una imagen válida."; }
        },
        {
          re: /^ensure this value contains only letters, numbers, and @/i,
          repl: function () { return "Asegúrate de que este valor contenga solo letras y números (y caracteres permitidos)."; }
        }
      ];

      function translateOne(msg) {
        if (!msg || !msg.trim()) return msg;
        var m = msg.trim();

        var lower = m.toLowerCase().replace(/\s+/g, ' ').trim();

        if (exactMap[lower]) return exactMap[lower];

        for (var i = 0; i < regexMap.length; i++) {
          var rule = regexMap[i];
          var match = m.match(rule.re);
          if (match) {
            return rule.repl(match);
          }
        }

        if (/required/i.test(m) && /field/i.test(m)) return "Este campo es obligatorio.";
        if (/valid email/i.test(m)) return "Introduce una dirección de correo electrónico válida.";
        if (/valid url/i.test(m)) return "Introduce una URL válida.";
        if (/valid number/i.test(m)) return "Introduce un número válido.";

        return m;
      }

      function translateErrorsContainer(container) {
        var children = Array.prototype.slice.call(container.querySelectorAll('.error-campo'));
        if (children.length) {
          children.forEach(function (ch) {
            var original = ch.textContent || '';
            var translated = translateOne(original);
            ch.textContent = translated;
          });
          return;
        }

        var text = (container.textContent || '').trim();
        if (!text) return;
        var parts = text.split(/\r?\n/).map(function (s) { return s.trim(); }).filter(Boolean);
        if (parts.length === 0) return;
        var translatedParts = parts.map(translateOne);
        container.textContent = translatedParts.join('\n');
      }

      document.addEventListener('DOMContentLoaded', function () {
        var all = document.querySelectorAll('.errores');
        all.forEach(function (el) {
          translateErrorsContainer(el);
        });

        var precioInputs = Array.prototype.slice.call(
          document.querySelectorAll('.precio-input, input[name$="precio"], input[id*="precio"]')
        );
        precioInputs.forEach(function (inp) {
          if (!inp) return;
          if (typeof inp.value === 'string' && inp.value.indexOf('$') !== -1) {
            inp.value = inp.value.replace(/\$/g, '');
          }
          inp.addEventListener('input', function () {
            if (this.value && this.value.indexOf('$') !== -1) {
              this.value = this.value.replace(/\$/g, '');
            }
          });
          inp.addEventListener('paste', function () {
            var self = this;
            setTimeout(function () {
              if (self.value && self.value.indexOf('$') !== -1) {
                self.value = self.value.replace(/\$/g, '');
              }
            }, 0);
          });
        });
      });
    })();
  </script>
</body>
</html>

producto_confirm_delete.html:

{% load static %}
<!doctype html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <title>Confirmar eliminación - {{ object.nombre }}</title>
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <style>
    * 
	{ 
	margin: 0; 
	padding: 0; 
	box-sizing: border-box; 
	}
	
    body 
	{
      font-family: Arial, Helvetica, sans-serif;
      background: #f5f6f8;
      color: #222;
      padding: 28px 16px;
      min-height: 100vh;
      -webkit-font-smoothing:antialiased;
    }

    .pagina 
	{ 
	max-width: 920px; 
	margin: 0 auto; 
	}

    .area-titulo 
	{
      text-align: center;
      margin-bottom: 18px;
    }
	
    .area-titulo h1 
	{
      font-size: 22px;
      color: #333;
      margin-bottom: 6px;
    }
	
    .meta 
	{
      color: #666;
      font-size: 0.95rem;
    }

    .tarjeta 
	{
      background: #fff;
      border-radius: 8px;
      box-shadow: 0 2px 10px rgba(0,0,0,0.06);
      padding: 24px;
      max-width: 720px;
      margin: 0 auto;
      border: 1px solid rgba(0,0,0,0.04);
    }

    .tarjeta h2 
	{
      font-size: 18px;
      color: #222;
      margin-bottom: 8px;
      word-break: break-word;
    }
	
    .tarjeta p.lead 
	{
      color: #444;
      line-height: 1.5;
      margin-bottom: 18px;
    }

    .acciones 
	{
      display: flex;
      gap: 10px;
      flex-wrap: wrap;
      justify-content: flex-end;
      margin-top: 8px;
    }

    .boton 
	{
      padding: 8px 14px;
      border-radius: 6px;
      text-decoration: none;
      font-weight: 700;
      font-size: 0.95rem;
      display: inline-block;
      transition: background-color 180ms ease, color 180ms ease, border-color 180ms ease;
      cursor: pointer;
      box-sizing: border-box;
      border: 0;
    }

    .boton:focus-visible 
	{
      outline: 3px solid rgba(21,156,228,0.35);
      outline-offset: 2px;
      border-radius: 6px;
    }

    .boton-eliminar 
	{
      background: #c0392b;
      color: #fff;
    }
	
    .boton-eliminar:hover 
	{
      background: #a83227;
      color: #fff;
    }

    .boton-cancelar 
	{
      background: #e0e0e0;
      color: #222;
      border: 1px solid #ccc;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }
	
    .boton-cancelar:hover 
	{
      background: #d3d3d3;
      color: #111;
      border-color: #bfbfbf;
    }

    .enlace-volver 
	{
      display: inline-block;
      margin-top: 14px;
      color: #333;
      text-decoration: none;
      font-weight: 700;
      border: 1px solid transparent;
      padding: 8px 12px;
      border-radius: 6px;
      transition: background-color 180ms ease, color 180ms ease;
      background: transparent;
    }
	
    .enlace-volver:hover 
	{
      background: #f0f0f0;
      color: #111;
    }

    @media (max-width: 720px) 
	{
      .tarjeta 
	  { 
	  padding: 18px; 
	  }
      .acciones 
	  { 
	  justify-content: center; 
	  }
    }
  </style>
</head>
<body>
  <div class="pagina">
    <div class="area-titulo">
      <h1>Confirmar eliminación</h1>
      <div class="meta">Producto: <strong>{{ object.nombre }}</strong></div>
    </div>

    <main class="tarjeta" role="main" aria-labelledby="confirm-title">
      <h2 id="confirm-title">Eliminar: &quot;{{ object.nombre }}&quot;</h2>
      <p class="lead">¿Estás seguro? Esta acción <strong>no se puede deshacer</strong>. Si confirmas, el producto se eliminará permanentemente.</p>

      <form method="post" novalidate>
        {% csrf_token %}
        <div class="acciones" role="group" aria-label="Acciones de confirmación">
          <button type="submit" class="boton boton-eliminar">Sí, eliminar</button>
          <a href="{% url 'productos:producto_detail' object.pk %}" class="boton boton-cancelar" role="button">Cancelar</a>
        </div>
      </form>

      <a href="{% url 'productos:producto_list' %}" class="enlace-volver">← Volver a la lista</a>
    </main>
  </div>
</body>
</html>

Ejecutar el servidor y probar:

python manage.py runserver

Lista: http://127.0.0.1:8000/productos/