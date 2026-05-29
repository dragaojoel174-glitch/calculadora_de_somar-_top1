from flask import Flask, request, jsonify
from flask_cors import CORS
from banco import db, Calculo

app= Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///historico.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/calcular", methods=['POST'])
def calcular():
    dados= request.get_json()
    n1= dados.get('numero1')
    n2= dados.get('numero2')

    soma= n1+n2

    novo_calculo=Calculo(num1=n1, num2=n2, resultado=soma)
    db.session.add(novo_calculo)
    db.session.commit()

    return jsonify({'resultado_da_soma':soma})

@app.route('/historico', methods=['GET'])
def buscar_historico():
    todos_os_calculos=Calculo.query.all()

    lista_historico=[]
    for c in todos_os_calculos:
        lista_historico.append({
            'id': c.id,
            'numero1': c.num1,
            'numero2': c.num2,
            'resultado': c.resultado

        })
    return jsonify(lista_historico)

if __name__=='__main__':
    app.run(port=5000)
