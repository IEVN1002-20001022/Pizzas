from wtforms import Form, StringField, IntegerField, SelectField, SelectMultipleField, DateField, SubmitField, validators

class ClienteForm(Form):
    nombre = StringField("Nombre", [
    validators.DataRequired(message='El campo es requerido')
    ])
    direccion = StringField("Dirección", [
    validators.DataRequired(message='El campo es requerido')
    ])
    Telefono = StringField("Teléfono", [
    validators.DataRequired(message='El campo es requerido')
    ])
    guardar_cliente = SubmitField("Guardar Cliente")


class PizzaForm(Form):
    tamano = SelectField(
    "Tamaño de la pizza",
    choices=[("chica", "Chica"), ("mediana", "Mediana"), ("grande", "Grande")],
    validators=[validators.DataRequired(message='Selecciona un tamaño')]
    )

    ingredientes = SelectMultipleField(
        "Ingredientes",
        choices=[("jamon", "Jamón"), ("pina", "Piña"), ("champinones", "Champiñones")],
        validators=[validators.DataRequired(message='Selecciona al menos un ingrediente')]
    )

    cantidad = IntegerField('Número de pizzas', validators=[
        validators.DataRequired(message='La cantidad es requerida'),
        validators.NumberRange(min=1, max=10, message='La cantidad debe ser entre 1 y 10')
    ], default=1)

    agregar = SubmitField("Agregar")
    quitar = SubmitField("Quitar")
    terminar = SubmitField("Terminar Pedido")
    ver_ventas = SubmitField('Ver Ventas', name='ver_ventas')
