import requests # type: ignore

def consulta_cep_xml():
    """1) Consulta um único CEP e retorna em XML"""
    url = 'https://viacep.com.br/ws/'
    cep = input('Digite o CEP (somente números): ')
    formato = '/xml/'
    r = requests.get(url + cep + formato)

    if r.status_code == 200:
        print('\nXML:')
        print(r.text)
    else:
        print('Não houve sucesso na requisição.')


def consulta_5_ceps():
    """2) Consulta 5 CEPs sequenciais"""
    url = 'https://viacep.com.br/ws/'
    formato = '/xml/'

    cep_base = int(input('Digite o CEP inicial (somente números): '))

    for i in range(5):
        cep = str(cep_base + i)
        print(f'\n🔹 Consultando CEP: {cep}')
        r = requests.get(url + cep + formato)

        if r.status_code == 200:
            print(r.text)
        else:
            print('Não houve sucesso na requisição.')


def consulta_por_endereco():
    """3) Consulta por endereço (Estado, Cidade e Rua)"""
    estado = input('Digite o estado (ex: MG): ').upper()
    cidade = input('Digite a cidade (ex: Belo Horizonte): ')
    rua = input('Digite o nome da rua (ex: Rua dos Aimores): ')

    url = f'https://viacep.com.br/ws/{estado}/{cidade}/{rua}/xml/'
    r = requests.get(url)

    if r.status_code == 200:
        print('\nResultado:')
        print(r.text)
    else:
        print('Não houve sucesso na requisição.')


def testar_url_invalida():
    """4) Tenta acessar uma URL inválida e exibe o retorno"""
    url = 'https://viacep.com.br/abc/'
    r = requests.get(url)

    print(f'\nCódigo de retorno: {r.status_code}')
    print('Texto retornado:')
    print(r.text)


def salvar_resultado_google():
    """5) Faz busca no Google e salva o resultado em arquivo"""
    termo = input('Digite o termo de busca: ')
    r = requests.get('http://www.google.com/search', params={'q': termo})

    if r.status_code == 200:
        nome_arquivo = 'resultado_google.html'
        with open(nome_arquivo, 'w', encoding='utf-8') as f:
            f.write(r.text)
        print(f'\nRequisição bem-sucedida! Resultado salvo em "{nome_arquivo}"')
    else:
        print('Não houve sucesso na requisição.')


# ================= MENU PRINCIPAL =================
while True:
    print('\n=== MENU DE OPERAÇÕES ===')
    print('1 - Consultar CEP (XML)')
    print('2 - Consultar 5 CEPs sequenciais')
    print('3 - Consultar por endereço')
    print('4 - Testar URL inválida')
    print('5 - Buscar no Google e salvar resultado')
    print('0 - Sair')

    opcao = input('\nEscolha uma opção: ')

    if opcao == '1':
        consulta_cep_xml()
    elif opcao == '2':
        consulta_5_ceps()
    elif opcao == '3':
        consulta_por_endereco()
    elif opcao == '4':
        testar_url_invalida()
    elif opcao == '5':
        salvar_resultado_google()
    elif opcao == '0':
        print('\nSaindo do programa...')
        break
    else:
        print('Opção inválida! Tente novamente.')
