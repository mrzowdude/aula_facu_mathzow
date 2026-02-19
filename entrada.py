nome = input('qual o seu nome?')
dominio = input('qual o seu domínio?')
senha = input('qual a senha?')
email = nome + '@' + dominio + '.com'

#especificar uma senha correta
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

#contar caracter da string
palavra_contar = 'banana'
print('Contar a letra b', palavra_contar.count('b') )
print('Contar a letra a', palavra_contar.count('a') )
print('Contar a letra n', palavra_contar.count('n') )


print(email)
a_c = email.count('a')
e_c = email.count('e')
i_c = email.count('i')
o_c = email.count('o')
u_c = email.count('u')

nova_senha = 'a' + str(a_c) + 'e' + str(e_c) + 'i' + str(i_c) + 'o' + str(o_c) + 'u' + str(u_c)
print(nova_senha)

#fazer um formulario

