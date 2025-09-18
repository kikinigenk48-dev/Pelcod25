hitung = "hasil toko alat tulisanya berapa?" #string
alat_yang_dibeli = 'buku + pensil' #alat apa saja yg kita beli string 
harga_buku = 5000 #integer dari harga buku
harga_pensil =  2000 #integer dari harga pensil
jumlah_buku = 2 #integer dari jumlah harga buku yang di beli
jumlah_pensil = 4 #integer dari jumlah harga pensil yang di beli
total_alat_tulis = jumlah_buku + jumlah_pensil #integer dari jumlah alat tulis yg di
total_buku = 10000 # int dari total buku  yg di kalikan 2 
total_pensil = 8000 # int dari total pensil yg di kalikan 4

#progam untuk menghitung total harga alat tulis yang di beli
print("hitung..." + hitung)
print('alat_yang_dibeli...' + alat_yang_dibeli + ' = '+ str((harga_buku * jumlah_buku) + (harga_pensil * jumlah_pensil)))
print('harga_buku adalah...' + str(harga_buku) + ' * ' + str(jumlah_buku) + ' = ' + str((harga_buku * jumlah_buku)))
print('harga_pensil...' + str(harga_pensil) + ' * ' + str(jumlah_pensil) + ' = ' + str ((harga_pensil * jumlah_pensil)))
print('total_alat_tulisnya_adalah...' + str('total_alat_tulis') + ' = ' + str(total_buku + total_pensil))