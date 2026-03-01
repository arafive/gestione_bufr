
import os

cartella = '/home/cfmi.arpal.org/daniele.carnevale/Scrivania/Repository/gestione_bufr'

path_file_bufr = f'{cartella}/Upperair-BUFR_ECMWF_d202310_c20231101' # Cartella eliminata. Dare path alla cartella BUFR/
nome_bufr = 'BTEF00012023103112.DC1.DAT'

comando = f'bufr_ls {path_file_bufr}/{nome_bufr} > {nome_bufr}.csv'
print(comando)
os.system(comando)

comando = f'sed -e \'s/\s\+/,/g\'  {nome_bufr}.csv > {nome_bufr}.csv.tmp && mv {nome_bufr}.csv.tmp {nome_bufr}.csv'
print(comando)
os.system(comando)

comando = f'sed -i \'1d\' {nome_bufr}.csv'
print(comando)
os.system(comando)

comando = f'head -n -3 {nome_bufr}.csv > {nome_bufr}.csv.tmp && mv {nome_bufr}.csv.tmp {nome_bufr}.csv'
print(comando)
os.system(comando)
