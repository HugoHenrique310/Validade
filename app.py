from flask import Flask, jsonify, render_template
from flask_pydantic_spec import FlaskPydanticSpec
import datetime
from datetime import datetime
from dateutil.relativedelta import relativedelta


app = Flask(__name__)

#   documentacao OpenAPI
spec = FlaskPydanticSpec('flask',
                         title='First API - SENAI',
                         version='1.0.0')
spec.register(app)

@app.route('/') #rota primeira pagina
def home():
    return 'Hello, World!'


@app.route('/calcular-validade/<data_fabricacao>/<int:dias>/<int:semanas>/<int:meses>/<int:anos>')
def calcular_validade(data_fabricacao, dias, semanas, meses, anos):
    try:
        fabricacao = datetime.strptime(data_fabricacao, '%Y-%m-%d')

        # 3. Calcula o vencimento usando relativedelta
        vencimento = fabricacao + relativedelta(
            days=dias,
            weeks=semanas,
            months=meses,
            years=anos
        )


        return jsonify({
            "data_cadastro_sistema": datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "periodo_validade_informado": {
                "dias": dias,
                "semanas": semanas,
                "meses": meses,
                "anos": anos
            },
            "data_fabricacao": fabricacao.strftime('%Y-%m-%d'),
            "data_vencimento": vencimento.strftime('%Y-%m-%d')
        })

    except ValueError:
        return jsonify({"erro": "Use o formato AAAA-MM-DD e valores numéricos nos parâmetros"}), 400


if __name__ == '__main__':
    app.run(debug=True)