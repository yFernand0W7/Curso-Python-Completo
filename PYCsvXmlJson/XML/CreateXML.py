import xml.etree.ElementTree as xml
import os
from os import makedirs, path

no_raiz = xml.Element("DadosPessoais")
no_pessoa = xml.Element("Pessoa", attrib={'Nome':'Rodrigo'})
no_cpf = xml.SubElement(no_pessoa, 'CPF')
no_cpf.text = '39695363830'
no_sexo = xml.SubElement(no_pessoa, 'Sexo')
no_sexo.text = 'Masculino'
no_endereco = xml.SubElement(no_pessoa, 'Endereco')
no_endereco.text = 'Rua 177'

no_raiz.append(no_pessoa)

arvore = xml.ElementTree(no_raiz)

caminho_pasta = r"C:\Users\User\Documents\Trilha Engenharia de Dados\PYCsvXmlJson\XML"

makedirs(caminho_pasta, exist_ok=True)

caminho_arquivo = path.join(caminho_pasta, 'dados_exemplos.xml')

with open(caminho_arquivo, 'wb') as files:
    arvore.write(files)