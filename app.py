from flask import Flask, render_template, request, make_response
import json
from datetime import datetime
import forms

app = Flask(__name__)
app.config['SECRET_KEY'] = 'clave-secreta'

precios = {"chica": 40, "mediana": 80, "grande": 120}

@app.route("/index", methods=["GET", "POST"])
def index():
    cliente_form = forms.ClienteForm(request.form)
    pizza_form = forms.PizzaForm(request.form)

    pedidos_cookie = request.cookies.get("pedido")
    ventas_cookie = request.cookies.get("ventas")

    pedidos = json.loads(pedidos_cookie) if pedidos_cookie else []
    ventas = json.loads(ventas_cookie) if ventas_cookie else []

    total_pedido = sum(p['subtotal'] for p in pedidos) if pedidos else 0

    if request.method == "POST":
        if pizza_form.agregar.data and pizza_form.validate():
            tam = pizza_form.tamano.data
            ing = pizza_form.ingredientes.data
            cant = pizza_form.cantidad.data
            subtotal = precios[tam] * cant

            pedidos.append({
                'tamano': tam,'ingredientes': ing,'cantidad': cant,'subtotal': subtotal
            })

            resp = make_response(render_template(
                'index.html',cliente_form=cliente_form,pizzas_form=pizza_form,pizzas=pedidos,total=sum(p['subtotal'] for p in pedidos),ventas=ventas,
                total_general=sum(v['total'] for v in ventas) if ventas else 0
            ))
            resp.set_cookie("pedido", json.dumps(pedidos))
            return resp
 
        if pizza_form.quitar.data:
            indice = int(request.form.get("quitar_index", -1))
            if 0 <= indice < len(pedidos):
                pedidos.pop(indice)

            resp = make_response(render_template(
                'index.html',cliente_form=cliente_form,pizzas_form=pizza_form,pizzas=pedidos,
                total=sum(p['subtotal'] for p in pedidos),
                ventas=ventas,
                total_general=sum(v['total'] for v in ventas) if ventas else 0
            ))
            resp.set_cookie("pedido", json.dumps(pedidos))
            return resp

        if cliente_form.guardar_cliente.data and cliente_form.validate():
            total_pedido = sum(p['subtotal'] for p in pedidos)
            nombre = cliente_form.nombre.data
            direccion = cliente_form.direccion.data
            telefono = cliente_form.Telefono.data 

            venta = {
                'nombre': nombre,'direccion': direccion,'telefono': telefono,'fecha': fecha,'total': total_pedido
            }
            ventas.append(venta)

            resp = make_response(render_template(
                'index.html',cliente_form=cliente_form, pizzas_form=pizza_form, pizzas=[],  total=0,ventas=ventas, total_general=sum(v['total'] for v in ventas)
            ))
            resp.set_cookie("ventas", json.dumps(ventas))
            resp.set_cookie("pedido", json.dumps([]))
            return resp

        if pizza_form.ver_ventas.data:
            total_general = sum(v['total'] for v in ventas)

    total_general = sum(v['total'] for v in ventas) if ventas else 0

    return render_template(
        'index.html', cliente_form=cliente_form,vpizzas_form=pizza_form, pizzas=pedidos, total=total_pedido, ventas=ventas,total_general=total_general
    )

if __name__ == "__main__":
    app.run(debug=True)
