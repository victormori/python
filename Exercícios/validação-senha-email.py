print("-------------------------------------")

criar_email = input("Digite seu email: ")
print("------Crie sua senha!!------")
criar_senha = input("Digite sua senha: ")
confirmar_senha = input("Confirme sua senha:")

while criar_senha != confirmar_senha:
    print("As senhas não estão iguais, por favor digite noavamente!")
    print("------Crie sua senha!!------")
    criar_senha = input("Digite sua senha: ")
    confirmar_senha = input("Confirme sua senha: ")

print("-------------------------------------")
print("-----------------BEM VINDO A TELA DE LOGIN-----------------")
confirme_email = input("Digite seu email: ")
senha_login = input("Digite sua senha: ")

while confirme_email != criar_email or senha_login != confirmar_senha:
    print("identificamos algo de erradono seu email ou senha, Tente novamente!")
    confirme_email = input("Digite seu email: ")
    senha_login = input("Digite sua senha: ")

print("-------------------------------------")
print("Bem vindo ao nosso site, Aproveite as ferramentas disponibilizadas!")



