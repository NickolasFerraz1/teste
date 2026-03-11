# --- Bloco 1: Criando a tabela CSV ---
# Passo 1: Importa o módulo 'csv', que fornece ferramentas para ler e escrever arquivos CSV.
import csv

# Passo 2: Abre (ou cria) o arquivo 'dados.csv' no modo de escrita ('w').
#          O parâmetro newline='' evita que linhas em branco extras sejam inseridas no arquivo.
with open('dados.csv', 'w', newline='') as csvfile:
    # Passo 3: Cria um objeto 'writer' que escreve linhas no arquivo CSV.
    writer = csv.writer(csvfile)

    # Passo 4: Escreve a primeira linha, que é o cabeçalho com os nomes das colunas.
    writer.writerow(['Nome', 'Idade', 'Cidade'])

    # Passo 5: Escreve as linhas de dados, uma para cada pessoa.
    writer.writerow(['Alice', 30, 'São Paulo'])
    writer.writerow(['Bob', 25, 'Rio de Janeiro'])
    writer.writerow(['Charlie', 35, 'Belo Horizonte'])
# Ao sair do bloco 'with', o arquivo é fechado automaticamente.

# --- Bloco 2: Lendo a tabela CSV com csv.reader ---
# Passo 1: Abre o arquivo 'dados.csv' no modo de leitura ('r').
with open('dados.csv', 'r') as csvfile:
    # Passo 2: Cria um objeto 'reader' que lê cada linha do CSV como uma lista de strings.
    reader = csv.reader(csvfile)

    # Passo 3: Itera sobre cada linha do arquivo.
    #          Cada 'row' é uma lista com os valores daquela linha.
    for row in reader:
        # Passo 4: Imprime a linha inteira (como lista) no console.
        print(row)

# --- Bloco 3: Lendo a tabela CSV com csv.DictReader ---
# Passo 1: Abre o arquivo 'dados.csv' no modo de leitura ('r').
with open('dados.csv', 'r') as csvfile:
    # Passo 2: Cria um objeto 'DictReader', que usa a primeira linha do CSV como
    #          cabeçalho e mapeia cada linha subsequente para um dicionário
    #          onde as chaves são os nomes das colunas.
    reader = csv.DictReader(csvfile)

    # Passo 3: Itera sobre cada linha do arquivo (exceto o cabeçalho).
    for row in reader:
        # Passo 4: Acessa os valores de cada coluna pelo nome e os imprime no console.
        print(row['Nome'], row['Idade'], row['Cidade'])
        