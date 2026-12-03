from flask import Flask, render_template, request

app = Flask(
    __name__,
    template_folder="progetto_viaggi/templates",
    static_folder="progetto_viaggi/static"
)

menu = [
    {"nome": "Home", "pagina": "homepage"},
    {"nome": "Tutti i viaggi", "pagina": "tutti_i_viaggi"},
    {"nome": "Destinazioni", "pagina": "destinazioni"},
    {"nome": "Chi siamo", "pagina": "chi_siamo"},
    {"nome": "Contatti", "pagina": "contatti"}
]

@app.route("/")
def homepage():
    return render_template("index.html", menu=menu)

@app.route("/tutti-i-viaggi")
def tutti_i_viaggi():
    return render_template("tutti_i_viaggi.html", menu=menu)

@app.route("/destinazioni")
def destinazioni():
    return render_template("destinazioni.html", menu=menu)

@app.route("/chi-siamo")
def chi_siamo():
    return render_template("chi_siamo.html", menu=menu)

@app.route("/contatti", methods=["GET", "POST"])
def contatti():

    if request.method == "POST":
        nome = request.form["nome"]

        return render_template(
            "contatti.html",
            menu=menu,
            nome=nome
        )

    return render_template("contatti.html", menu=menu)


if __name__ == "__main__":
    app.run(debug=True)