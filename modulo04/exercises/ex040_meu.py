# Implemente um exportador de dados funcional para JSON e XML

import json
from xml.etree import ElementTree as ET

class Aluno:
    def __init__(self, nome, serie):
        self.nome = nome
        self.serie = serie

class Usuario:
    def __init__(self, nome, email):
        self.nome = nome
        self.email = email
    
    def __str__(self):
        return f'nome:{self.nome}-email:{self.email}'

class JSON:
    def __init__(self):
        pass
    
    def exportar(self, dados):
        lista = []
        for d in dados:
            dado = d.__dict__
            lista.append(dado)

        return json.dumps(lista, indent=4, ensure_ascii=False)

class XML:
    def __init__(self):
        pass
    
    def exportar(self, d):
        raiz = ET.Element("dados")

        for dado in d:
            item = ET.SubElement(raiz, type(d).__name__)
            for chave, valor in dado.__dict__.items():
                campo = ET.SubElement(item, chave)
                campo.text = str(valor)
        ET.indent(raiz, space=" ")
        xml_text = ET.tostring(raiz, encoding="unicode")
        return xml_text


def exportar_dados(metodo, d):
    return metodo.exportar(d)

def main():

    usuarios = [
        Usuario("Matheus", "matheus123@gmail.com"),
        Usuario("Raiane", "raiane123@gmail.com")
    ]
    dado_json = exportar_dados(JSON(), usuarios)
    print(dado_json)

    dado_XML = exportar_dados(XML(), usuarios)
    print(dado_XML)

main()