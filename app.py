from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="emanuel",
    database="carrito"
)

@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/agregar", methods=["POST"])   # -->verificar el funcionamiento
def agregar():

    id_producto = request.form["id_producto"]
    cantidad = int(request.form["cantidad"])

    cursor = conexion.cursor(buffered=True)

    # Verificar stock
    cursor.execute(
        """
        SELECT stock
        FROM productos
        WHERE id_prod = %s
        """,
        (id_producto,)
    )

    resultado = cursor.fetchone()

    if resultado is None:
        return "Producto inexistente"

    stock = resultado[0]

    if stock < cantidad:
        return "No hay suficiente stock"

    cursor.execute(
        """
        INSERT INTO carrito (id_producto, cantidad)
        VALUES (%s, %s)
        """,
        (id_producto, cantidad)
    )

    conexion.commit()

    return redirect("/carrito")


@app.route("/carrito")
def carrito():

    cursor = conexion.cursor()

    cursor.execute(
        """
        SELECT c.id_carrito,
               p.nombre,
               p.precio,
               c.cantidad
        FROM carrito c
        INNER JOIN productos p
            ON c.id_producto = p.id_prod
        """
    )

    productos = cursor.fetchall()

    total = 0

    for producto in productos:

        precio = producto[2]
        cantidad = producto[3]

        total += precio * cantidad

    cursor.close()

    return render_template(
        "agregar.html",
        productos=productos,
        total=total
    )

@app.route("/sumar_cantidad", methods=["POST"])
def sumar_cantidad():

    id_carrito = request.form["id_carrito"]

    cursor = conexion.cursor()

    # Obtener producto y cantidad actual
    cursor.execute(
        """
        SELECT id_producto, cantidad
        FROM carrito
        WHERE id_carrito = %s
        """,
        (id_carrito,)
    )

    resultado = cursor.fetchone()

    if resultado is None:
        cursor.close()
        return redirect("/carrito")

    id_producto = resultado[0]
    cantidad_actual = resultado[1]

    # Obtener stock disponible
    cursor.execute(
        """
        SELECT stock
        FROM productos
        WHERE id_prod = %s
        """,
        (id_producto,)
    )

    stock = cursor.fetchone()[0]

    # Verificar stock antes de aumentar
    if cantidad_actual >= stock:

        cursor.close()

        return """
        <h2>No hay suficiente stock disponible</h2>
        <a href='/carrito'>Volver al carrito</a>
        """

    cursor.execute(
        """
        UPDATE carrito
        SET cantidad = cantidad + 1
        WHERE id_carrito = %s
        """,
        (id_carrito,)
    )

    conexion.commit()

    cursor.close()

    return redirect("/carrito")

@app.route("/restar_cantidad", methods=["POST"])
def restar_cantidad():

    id_carrito = request.form["id_carrito"]

    cursor = conexion.cursor()

    cursor.execute(
        """
        UPDATE carrito
        SET cantidad = cantidad - 1
        WHERE id_carrito = %s
        AND cantidad > 1
        """,
        (id_carrito,)
    )

    conexion.commit()

    cursor.close()

    return redirect("/carrito")

@app.route("/eliminar_producto", methods=["POST"])
def eliminar_producto():

    id_carrito = request.form["id_carrito"]

    cursor = conexion.cursor()

    cursor.execute(
        """
        DELETE FROM carrito
        WHERE id_carrito = %s
        """,
        (id_carrito,)
    )

    conexion.commit()

    cursor.close()

    return redirect("/carrito")


@app.route("/comprar", methods=["POST"])
def comprar():

    cursor = conexion.cursor()

    cursor.execute(
        """
        SELECT id_producto, cantidad
        FROM carrito
        """
    )

    productos = cursor.fetchall()

    # Verificar stock antes de comprar
    for producto in productos:

        id_producto = producto[0]
        cantidad = producto[1]

        cursor.execute(
            """
            SELECT stock
            FROM productos
            WHERE id_prod = %s
            """,
            (id_producto,)
        )

        stock = cursor.fetchone()[0]

        if stock < cantidad:

            cursor.close()

            return f"""
            <h2>Stock insuficiente para el producto ID {id_producto}</h2>
            <a href='/carrito'>Volver al carrito</a>
            """

    # Descontar stock
    for producto in productos:

        id_producto = producto[0]
        cantidad = producto[1]

        cursor.execute(
            """
            UPDATE productos
            SET stock = stock - %s
            WHERE id_prod = %s
            """,
            (cantidad, id_producto)
        )

    # Vaciar carrito
    cursor.execute(
        """
        DELETE FROM carrito
        """
    )

    conexion.commit()

    cursor.close()

    return render_template("gracias.html")

if __name__ == "__main__":
    app.run(debug=True)