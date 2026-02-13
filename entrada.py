nome = input('qual o seu nome?')
dominio = input('qual o seu domínio?')
senha = input('qual a senha?')
email = nome + '@' + dominio
#
if senha == 'M4T8':
    print('ola',nome,'seja bem vindo ao seu mundo. seu email é',email,'!')
else:
    print('senha incorreta!')
