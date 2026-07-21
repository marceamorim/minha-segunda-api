from flask import Flask, jsonify, request
import os
from models import db, Tarefas, Alunos
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/', methods=["GET"])
def home():
    return jsonify({
        "mensagem":"API com banco de dados funcionando!"
    }), 200

@app.route('/health', methods=['GET'])
def health():
    return jsonify({
        'status': 'ok'
    })


@app.route('/alunos',methods=['GET'])
def listar_alunos():
    consulta=db.select(Alunos).order_by(Alunos.id)
    resultado=db.session.execute(consulta)
    alunos = resultado.scalars().all()

    lista_alunos=[]

    for aluno in alunos:
        lista_alunos.append(aluno.to_dict())

    return jsonify(lista_alunos), 200


@app.route('/alunos', methods=["POST"])
def criar_aluno():
    data = request.get_json()


    if not data:
        return jsonify({
            "erro":"Nenhum dado enviado."
        }),

    campos_obrigatorios=["nome", "curso", "efetivado"]

    for campo in campos_obrigatorios:
        if campo not in data:
            return jsonify({
                "erro":f"O campo {campo} é obrigatorio."
            })

    novo_aluno = Alunos(
        nome=data['nome'],
        curso=data['curso'],
        efetivado=data.get('efetivado', False)
    )
    db.session.add(novo_aluno)
    db.session.commit()
    return jsonify(novo_aluno.to_dict()), 201


@app.route('/alunos/<int:id_alunos>', methods=['GET'])
def buscar_alunos(id_alunos):
    aluno=db.session.get(Alunos, id_alunos)

    if aluno is None:
        return jsonify({
            "erro":"Aluno não encontrada."
        }), 404

    return jsonify(aluno.to_dict()), 200


@app.route('/alunos/<int:id_alunos>', methods=['PUT'])
def atualizar_alunos(id_alunos):
    dados= request.get_json()
    if not dados:
        return jsonify({
            "erro":"Nenhum dado enviado."
        }),400

    campos_obrigatorios=["nome", "curso", "efetivado"]
    for campo in campos_obrigatorios:
        if campo not in dados:
            return jsonify({
                "erro":f"Campo {campo} é obrigatório."
            }),400

    aluno= db.session.get(Alunos, id_alunos)
    if aluno is None:
        return jsonify({
            "erro":"Tarefa não encontrada."
        }), 404

    aluno.nome=dados['nome']
    aluno.curso=dados['curso']
    aluno.efetivado=dados['efetivado']

    db.session.commit()

    return jsonify(aluno.to_dict()), 201


@app.route('/alunos/<int:id_alunos>', methods=['PATCH'])
def alterar_alunos(id_alunos):
    dados= request.get_json()
    if not dados:
        return jsonify({
            "erro":"Nenhum dado foi enviado."
        }), 400
    aluno=db.session.get(Alunos, id_alunos)

    if aluno is None:
        return jsonify({"erro":"Aluno não encontrado."}), 404

    if "nome" in dados:
        aluno.nome=dados['nome']
    if "curso" in dados:
        aluno.curso=dados['curso']
    if "efetivado" in dados:
        aluno.efetivado=dados['efetivado']

    db.session.commit()
    return jsonify(aluno.to_dict()), 200


@app.route('/alunos/<int:id_alunos>', methods=['DELETE'])
def excluir_aluno(id_alunos):

    aluno=db.session.get(Alunos, id_alunos)

    if aluno is None:
        return jsonify({"erro":"Aluno não encontrado."}), 404

    db.session.delete(aluno)
    db.session.commit()

    return jsonify({"mensagem":"Aluno eliminado com sucesso."}), 200





@app.route('/tarefas/<int:id_tarefas>', methods=['DELETE'])
def excluir_tarefas(id_tarefas):

    tarefa=db.session.get(Tarefas, id_tarefas)

    if tarefa is None:
        return jsonify({"erro":"Tarefa não encontrada."}), 404

    db.session.delete(tarefa)
    db.session.commit()

    return jsonify({"erro":"Tarefa eliminada com sucesso."}), 200



@app.route('/tarefas', methods=["POST"])
def criar_tarefas():
    data = request.get_json()


    if not data:
        return jsonify({
            "erro":"Nenhum dado enviado."
        }),

    campos_obrigatorios=["titulo", "descricao"]

    for campo in campos_obrigatorios:
        if campo not in data:
            return jsonify({
                "erro":f"O campo {campo} é obrigatorio."
            })

    nova_tarefa = Tarefas(
        titulo=data['titulo'],
        descricao=data['descricao'],
        concluida=data.get('concluida', False)
    )
    db.session.add(nova_tarefa)
    db.session.commit()
    return jsonify(nova_tarefa.to_dict()), 201


@app.route('/tarefas', methods=['GET'])
def listar_tarefas():
#Criar a consulta
    consulta=db.select(Tarefas).order_by(Tarefas.id)

#Executa a consulta e salva na variável 'resultado'
    resultado=db.session.execute(consulta)

#Salva os resultados na variável tarefas
    tarefas = resultado.scalars().all()

    lista_tarefas=[]

    for tarefa in tarefas:
        lista_tarefas.append(tarefa.to_dict())

    return jsonify(lista_tarefas), 200


@app.route('/tarefas/<int:id_tarefas>', methods=['GET'])
def buscar_tarefas(id_tarefas):
    tarefa=db.session.get(Tarefas, id_tarefas)

    if tarefa is None:
        return jsonify({
            "erro":"Tarefa não encontrada."
        }), 404

    return jsonify(tarefa.to_dict()), 200


@app.route('/tarefas/<int:id_tarefas>', methods=['PUT'])
def atualizar_tarefas(id_tarefas):
    dados= request.get_json()
    if not dados:
        return jsonify({
            "erro":"Nenhum dado enviado."
        }),400

    campos_obrigatorios=["titulo", "descricao", "concluida"]
    for campo in campos_obrigatorios:
        if campo not in dados:
            return jsonify({
                "erro":f"Campo {campo} é obrigatório."
            }),400

    tarefa= db.session.get(Tarefas, id_tarefas)
    if tarefa is None:
        return jsonify({
            "erro":"Tarefa não encontrada."
        }), 404

    tarefa.titulo=dados['titulo']
    tarefa.descricao=dados['descricao']
    tarefa.concluida=dados['concluida']

    db.session.commit()

    return jsonify(tarefa.to_dict()), 201


@app.route('/tarefas/<int:id_tarefas>', methods=['PATCH'])
def alterar_tarefas(id_tarefas):
    dados= request.get_json()
    if not dados:
        return jsonify({
            "erro":"Nenhum dado foi enviado."
        }), 400
    tarefa=db.session.get(Tarefas, id_tarefas)

    if tarefa is None:
        return jsonify({"erro":"Tarefa não encontrada."}), 404

    if "titulo" in dados:
        tarefa.titulo=dados['titulo']
    if "descricao" in dados:
        tarefa.descricao=dados['descricao']
    if "concluida" in dados:
        tarefa.concluida=dados['concluida']

    db.session.commit()
    return jsonify(tarefa.to_dict()), 200


app.route('/tarefas/<int:id_tarefas>', methods=['DELETE'])
def excluir_tarefas(id_tarefas):

    tarefa=db.session.get(Tarefas, id_tarefas)

    if tarefa is None:
        return jsonify({"erro":"Tarefa não encontrada."}), 404

    db.session.delete(tarefa)
    db.session.commit()

    return jsonify({"erro":"Tarefa eliminada com sucesso."}), 200


@app.route('/tarefas/<int:id_tarefas>', methods=['DELETE'])
def deletar_tarefa(id_tarefas):
    tarefa = db.session.get(Tarefas, id_tarefas)
    if tarefa is None:
        return jsonify({"erro": "Tarefa não encontrada"}), 404

    db.session.delete(tarefa)
    db.session.commit()

    return jsonify({"mensagem": "Tarefa deletada"}), 200

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)  