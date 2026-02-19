nome = input('qual o seu nome?')
dominio = input('qual o seu domínio?')
senha = input('qual a senha?')
email = nome + '@' + dominio + '.com'

#
if senha == 'M4T8':
    print('ola',nome,'seja bem vindo ao seu mundo. seu email é',email,'!')

else:
    print('senha incorreta!')

palavra = 'jaca'
#colocar a string como toda maiuscula
print('Colocando o texto em maiuscula: ', palavra.upper())

PALAVRA = 'JACA'
#colocar a string como toda minuscula
print('Colocando o texto em minuscula: ', PALAVRA.lower())
