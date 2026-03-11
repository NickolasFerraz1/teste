#criando tabela .csv

import csv
with open('dados.csv', 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(['Nome', 'Idade', 'Cidade'])
    writer.writerow(['Alice', 30, 'São Paulo'])
    writer.writerow(['Bob', 25, 'Rio de Janeiro'])
    writer.writerow(['Charlie', 35, 'Belo Horizonte'])  
#lendo tabela .csv
with open('dados.csv', 'r') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        print(row)

import csv
with open('dados.csv', 'r') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row['Nome'], row['Idade'], row['Cidade'])
        