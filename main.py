# menu

def menu():
    print("""\n
        # 1 - Saldo 
        # 2 - Deposito
        # 3 - Saque
        # 4 - Historico
        # 5 - Sair
        \n""")
    
#função saldo

def sacar(saldo, historico):  #, deposito, historico
        sacar = float(input("Valor para saque? "))
        if sacar > saldo:
            print("\nSaldo insulficiente! ")
        else:
            saldo -= sacar
            historico.append(f"Saque R${sacar:.2f}")
            print(f"Saque {sacar} realizado com sucesso!")
        return saldo
    
def depositar(saldo, historico):
    valor = float(input("Valor do depósito: "))
    saldo += valor
    historico.append(f"Depósito R$ {valor:.2f}")
    return saldo
        
def ver_saldo(saldo):
    print(f"Saldo R$ {saldo:.2f}")
    

def ver_historico(historico):
    for transacao in historico:
        print(transacao)



# programa principal 
saldo = 0.0
historico = []

  
while True:
    
    menu()
    
    opcao = int(input("Digite o a opção da transação: "))
    
    if opcao == 1:
        ver_saldo(saldo)
        
    elif opcao == 2:
        saldo = depositar(saldo, historico)

    
    elif opcao == 3:
        saldo = sacar(saldo, historico)
        
    elif opcao == 4:
        print("========= Histórico =========")
        ver_historico(historico)
    
    elif opcao == 5:
        print("Sair, Obrigado por usar o banck online\n")
        break
    
    else:
        print("Opção errado")
        