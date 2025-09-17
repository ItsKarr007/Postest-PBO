#><><><><<><><><><><><><><><><
# Class: Main
#><><><><<><><><><><><><><><><


class Main:
    def _init_(self):
        pass

    def main(self): 
        pass
    def uiLogin(self): 
        pass
    def uiMenu(self): 
        pass
    def uiHitungPembayaran(self): 
        pass
    def uiCetakStruk(self): 
        pass

#><><><><<><><><><><><><><><><
# Class: LoginKasir
#><><><><<><><><><><><><><><><


class LoginKasir:
    def _init_(self, username, password):
        self.username = username
        self.password = password

    def validasiLogin(self): 
        pass
    def logout(self): 
        pass


#><><><><<><><><><><><><><><><
# Class: KoneksiDatabase
#><><><><<><><><><><><><><><><


class KoneksiDatabase:
    def _init_(self, host, database, username, password):
        self.host = host
        self.database = database
        self.username = username
        self.password = password

    def membukaKoneksi(self): 
        pass
    def eksekusiQuerySelect(self): 
        pass
    def eksekusiQueryInsert(self): 
        pass
    def eksekusiQueryUpdate(self): 
        pass
    def eksekusiQueryDelete(self): 
        pass
    def tutupKoneksi(self): 
        pass

#><><><><<><><><><><><><><><><
# Class: HitungPembayaran
#><><><><<><><><><><><><><><><


class HitungPembayaran:
    def _init_(self, idMenu, namaMenu, harga, jumlah):
        self.idMenu = idMenu
        self.namaMenu = namaMenu
        self.harga = harga
        self.jumlah = jumlah
        self.totalHarga = 0

    def insertPembayaran(self):
        pass
    def updatePembayaran(self): 
        pass
    def deletePembayaran(self): 
        pass
    def cariDataPembayaranByIdMenu(self): 
        pass

#><><><><<><><><><><><><><><><
# Class: PembayaranTunai
#><><><><<><><><><><><><><><><


class PembayaranTunai:
    def _init_(self):
        pass

    def hitungTotalHarga(self): 
        pass

#><><><><<><><><><><><><><><><
# Class: PembayaranByCard
#><><><><<><><><><><><><><><><


class PembayaranByCard:
    def _init_(self):
        pass

    def hitungTotalHarga(self): 
        pass

#><><><><<><><><><><><><><><><
# Class: TabelHitungPembayaran
#><><><><<><><><><><><><><><><


class TabelHitungPembayaran:
    def _init_(self, idMenu, namaMenu, harga, jumlah, totalHarga):
        self.idMenu = idMenu
        self.namaMenu = namaMenu
        self.harga = harga
        self.jumlah = jumlah
        self.totalHarga = totalHarga

    def setIdMenu(self, val): 
        pass
    def getIdMenu(self): 
        pass
    def setNamaMenu(self, val): 
        pass
    def getNamaMenu(self): 
        pass
    def setHarga(self, val): 
        pass
    def getHarga(self): 
        pass
    def setJumlah(self, val): 
        pass
    def getJumlah(self): 
        pass
    def setTotalHarga(self, val): 
        pass
    def getTotalHarga(self): 
        pass

#><><><><<><><><><><><><><><><
# Class: TabelPembayaranByCard
#><><><><<><><><><><><><><><><


class TabelPembayaranByCard:
    def _init_(self, idCard, jenisCard, namaBank, totalHarga):
        self.idCard = idCard
        self.jenisCard = jenisCard
        self.namaBank = namaBank
        self.totalHarga = totalHarga

    def setIdCard(self, val): 
        pass
    def getIdCard(self): 
        pass
    def setJenisCard(self, val): 
        pass
    def getJenisCard(self): 
        pass
    def setNamaBank(self, val): 
        pass
    def getNamaBank(self): 
        pass
    def setTotalHarga(self, val): 
        pass
    def getTotalHarga(self): 
        pass

#><><><><<><><><><><><><><><><
# Class: CetakStruk
#><><><><<><><><><><><><><><><


class CetakStruk:
    def _init_(self):
        pass

    def cetakStruk(self): 
        pass

#><><><><<><><><><><><><><><><
# Class: TabelCetakStruk
#><><><><<><><><><><><><><><><

class TabelCetakStruk:
    def _init_(self, noStruk, totalHarga):
        self.noStruk = noStruk
        self.totalHarga = totalHarga
