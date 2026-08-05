#projeto banco.py
 
#salva a conta do usuario
nomes = []
senhas = []


while True:
          
          #menu
	print("1 - login")
	print("2 - cadastrar")
	print("3 - sair")

	opcao = int(input("DIGITE A OPCAO DESEJADA:"))

	if opcao == 2:
		nome = input("DIGITE SEU NOME:")
		senha = input("DIGITE SUA SENHA:")
		if nome in nomes:
				print("nome ja esta sendo usado")
		nomes.append(nome)
		senhas.append(senha)

	if opcao == 3:
				break
				
			

	if opcao == 1:
		nomelogin = input("DIGITE O NOME:")
		senhalogin = input("DIGITE A SENHA:")
		if senhalogin in senhas:
			print("4 - VER SALDO")