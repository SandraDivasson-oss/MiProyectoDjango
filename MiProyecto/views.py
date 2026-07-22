from django.http import HttpResponse
import datetime
from django.template import Template, Context
from django.shortcuts import render

# Request: para realizar peticiones
# HttpResponse: Para enviar la respuesta usando protocolo HTTP

#creando mi primer vista
def bienvenida(request):
    return HttpResponse("Bienvenid@ a...Primera Vista de Sandra")

#creando mi segunda vista
def bienvenidaverde(request):
    return HttpResponse("<p style='color:green'> Bienvenid@ a...Segunda Vista de Sandra en color verde. </p>")

#creando una vista que reciba parametro
#usare el ejemplo de las categorias por edad
def categoriaEdad(request, edad):
    if edad>=18:
        if edad>=60:
            categoria = "Tercera Edad."
        else: 
            categoria = "Adultez."
    else:
        if edad<10:
            categoria = "Infancia."
        else:
            categoria = "Adolescencia."
    resultado = "<h1> Categoria de Edad: %s </h1>" %categoria
    return HttpResponse(resultado)

#creando una vista que muestre la fecha actual
#usare datetime asique lo importare arriba

def fecha(request):
    respuesta="<h1>Fecha Actual: {0} </h1>".format(datetime.datetime.now().strftime("%A %d/%m/%y %H:%M:%S"))
    return HttpResponse(respuesta)

#creando una vista que contenga html y dos parametros

def contenidoHtml(request, nombre, edad):
    contenido= """
    <html>
    <body>
    <h1 style='color:red'>Mi nombre es:</h1>
    <p>Nombre: %s / Edad: %s </p>
    </body>
    </html>
    """ %(nombre, edad)
    return HttpResponse(contenido)

def miPrimeraPlantilla(request):
    plantillaExterna= open("C:/MiProyecto/MiProyecto/plantillas/miPrimeraPlantilla.html")
    template = Template(plantillaExterna.read())
    plantillaExterna.close()
    contexto = Context()
    documento =template.render(contexto)
    return HttpResponse(documento)

def plantillaParametros(request):

    nombre = "Sandra"
    curso = "UTN"
    fechaActual = datetime.datetime.now()
    plantillaExterna= open("C:/MiProyecto/MiProyecto/plantillas/plantillaQueRecibeParametros.html")
    template = Template(plantillaExterna.read())
    plantillaExterna.close()
    contexto = Context({'nombre': nombre, 'curso': curso, 'fecha': fechaActual})
    documento =template.render(contexto)
    return HttpResponse(documento)

def pagina_about(request):
    return render(request, 'about.html')

def pagina_contacto(request):
    return render(request, 'contacto.html')

def pagina_home(request):
    return render(request, 'home.html')

def pagina_login(request):
    return render(request, 'login.html')

def pagina_register(request):
    return render(request, 'register.html')
