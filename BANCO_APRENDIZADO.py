# INICIO TITULAR , NUMERO , SALDO E ESCOLHA.
from time import sleep
def formatar_moeda(valor):
    formatado = f'{valor:,.2f}'
    formatado = formatado.replace (',' , 'X')
    formatado = formatado.replace ('.', ',')
    formatado = formatado.replace('X', '.')
    return f'R$ {formatado}'
def apresentar_conta(titular, numero_conta, saldo_atual):
    print(f'''BEM VINDO(A) {titular} - {numero_conta}
SEU SALDO INICIAL É DE: {formatar_moeda(saldo_atual)}''')
def realizar_deposito(saldo_atual, deposito):
    saldo_atual += deposito
    return saldo_atual
def realizar_saque(saldo_atual, saque):
    saldo_atual -= saque
    return saldo_atual
def mostrar_historico(historico):
    for numero, operacao in enumerate(historico, start=1):
        print(f'OPERAÇÃO {numero} - {operacao}')
def mostrar_relatorio(titular, numero_conta, saldo_atual,
        qtd_deposito, qtd_saque,
        total_depositado, total_sacado):
    print(f'RESUMO DA CONTA DE {titular}')
    sleep(0.50)
    print(f'{formatar_moeda(saldo_atual)} É SEU SALDO ATUAL.')
    sleep(0.50)
    print('=' * 20)
    print(f'TITULAR: {titular}')
    sleep(0.50)
    print(f'NÚMERO DA CONTA: {numero_conta}')
    sleep(0.50)
    print(f'DEPÓSITO REALIZADOS: {qtd_deposito}')
    sleep(0.50)
    print(f'SAQUES REALIZADOS: {qtd_saque}')
    sleep(0.50)
    print(f'TOTAL DEPOSITADO: {formatar_moeda(total_depositado)}')
    sleep(0.50)
    print(f'TOTAL SACADO: {formatar_moeda(total_sacado)}')
    sleep(0.50)
    print('=' * 20)
sleep(0.30)
while True:
    titular = str(input('DIGITE SEU NOME COMPLETO: ')).strip().upper()
    if not titular or not titular.replace(' ', '').isalpha():
        print('\033[1;31mERRO\033[m')
    else:
        break
sleep(0.40)
while True:
    try:
        numero_conta = int(input('DIGITE SEU NÚMERO DA CONTA (IDENTIFICADOR): '))
    except ValueError:
        print('\033[1;31mERRO\033[m')
        continue
    if numero_conta <= 0:
        print('\033[1;31mINVÁLIDO!\033[m')
        continue
    else:
        break
sleep(0.40)
while True:
    try:
        saldo_atual = float(input('DIGITE SEU SALDO INICIAL: R$ '))
    except ValueError:
        print('\033[1;31mERRO\033[m')
        continue
    if saldo_atual < 0:
        print('\033[1;31mINVÁLIDO!\033[m')
        continue
    else:
        break
sleep(0.40)
print('=' * 20)
sleep(0.30)
# BEM VINDO
apresentar_conta(titular, numero_conta, saldo_atual)
sleep(0.70)
print('=' * 20)
sleep(0.50)
# WHILE E IF , ELIF, ELSE.
qtd_deposito = 0
qtd_saque = 0
total_depositado = 0
total_sacado = 0
historico = []
while True:
    try:
        escolha = int(input('''PARA COMEÇARMOS ESCOLHA UMA DAS OPÇÕES:
    [1] DEPÓSITO
    [2] SAQUE
    [3] CONSULTA DEPÓSITO
    [4] CONSULTA SAQUE
    [5] HISTÓRICO
    [6] RELATÓRIO DA CONTA
        ='''))
    except ValueError:
        print('\033[1;31mERRO\033[m')
        continue
    if escolha == 1:
        try:
            deposito = float(input('SEU DEPÓSITO R$'))
        except ValueError:
            print('\033[1;31mERRO\033[m')
            continue
        if deposito <= 0:
            print('\033[1;31mERROR\033[m')
            continue
        else:
            saldo_atual = realizar_deposito(saldo_atual, deposito)
            qtd_deposito += 1
            total_depositado += deposito
            historico.append(f'DEPÓSITO: {formatar_moeda(deposito)}')
            print(f'O valor depositado foi {formatar_moeda(deposito)} FICANDO {formatar_moeda(saldo_atual)}')
    elif escolha == 2:
        try:
            saque = float(input('VALOR DE SEU SAQUE R$'))
        except ValueError:
            print('\033[1;31mERRO\033[m')
            continue
        if saque <= 0:
            print('\033[1;31mERROR\033[m')
            continue
        elif saque > saldo_atual:
            print('\033[1;31mSALDO INSUFICIENTE!\033[m')
            continue
        else:
            saldo_atual = realizar_saque(saldo_atual, saque)
            qtd_saque += 1
            total_sacado += saque
            historico.append(f'SAQUE: {formatar_moeda(saque)}')
            print(f'VALOR SACADO FOI DE {formatar_moeda(saque)}, FICANDO {formatar_moeda(saldo_atual)}')
    elif escolha == 3:
        print('CONSULTA DO DEPÓSITO:')
        print(f'TOTAL DEPOSITADO: {formatar_moeda(total_depositado)}. QUANTIDADE DE DEPÓSITOS: {qtd_deposito}')
    elif escolha == 4:
        print('CONSULTA DO SAQUE:')
        print(f'TOTAL SACADO: {formatar_moeda(total_sacado)}. QUANTIDADE DE SAQUES: {qtd_saque}')
        sleep(0.50)
        print('=' * 20)
        sleep(0.50)
    elif escolha == 5:
        print('OPERAÇÃO/HISTÓRICO')
        mostrar_historico(historico)
        sleep(0.50)
        print(f'''O DEPÓSITO TOTAL {formatar_moeda(total_depositado)}
O SAQUE TOTAL {formatar_moeda(total_sacado)}
O SALDO ATUAL: {formatar_moeda(saldo_atual)}''')
    elif escolha == 6:
        mostrar_relatorio(titular, numero_conta, saldo_atual,
                          qtd_deposito, qtd_saque,
                          total_depositado, total_sacado)
    else:
        print('ERROR')
    while True:
        encerrar = input('DESEJA FINALIZAR? [S/N] ').strip().upper()
        if encerrar == 'S' or encerrar == 'N':
            break
        else:
            print('\033[1;31mERRO\033[m')
    if encerrar == 'S':
        sleep(0.50)
        print('FINALIZANDO...')
        break