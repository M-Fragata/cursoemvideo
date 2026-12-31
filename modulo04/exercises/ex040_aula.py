
class Usuario():
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

class Aluno():
    def __init__(self, nome, curso, periodo):
        self.nome = nome
        self.curso = curso
        self.periodo = periodo

class XML():
    def exportar(self, dados):
        import xml.etree.ElementTree as et
        nome = dados[0].__class__.__name__.lower()
        pai = et.Element('dados')

        for item in dados:
            filho = et.SubElement(pai, nome)
            for chave, valor in item.__dict__.items():
                neto = et.SubElement(filho, chave)
                neto.text = str(valor)

        et.indent(pai, space="\t")
        return et.tostring(pai, encoding='unicode', xml_declaration=True)

        print(f'Expordando dados de {dados} para XML!')

class JSON():
    def exportar(self, dados):
        from json import dumps

        lista = []
        for item in dados:
            lista.append(item.__dict__)
        
        return dumps(lista, ensure_ascii=False, indent=2)
        

def exportar_dados(metodo, dados):
    return metodo.exportar(dados)

def main():

    usuarios = [
        Usuario("Matheus", 'matheus@gmail.com'),
        Usuario("Maria", 'Maria@gmail.com'),
        Usuario("Marcos", 'Marcos@gmail.com')
    ]

    alunos = [
        Aluno("Pedro", "Engenharia de Software", "4º Período"),
        Aluno("Clara", "Engenharia da Computacão", "6º Período"),
    ]

    print(exportar_dados(JSON(), usuarios))
    print(exportar_dados(XML(), alunos))

main()