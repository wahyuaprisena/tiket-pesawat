from dataclasses import dataclass

@dataclass
class penumpang:
    nama_penumpang : str
    keberangkatan : str 
    tujuan : str

@dataclass
class jadwal:
    tanggal :int
    bulan :int 
    tahun : int 
    jam :int 
    menit :int
    

@dataclass
class tiket:
    harga : int
    diskon : float
    totalbayar :int 
    gate : int 
    nomor_kursi : int 

@dataclass
class pesawat:
    nama_pesawat : str
    tamu : penumpang 
    boardingpass :tiket
    takeoff : jadwal 
    tiba : jadwal 

max_kursi = 50 
kursi_tersedia = [0] * (max_kursi + 1)
stok_tiket = max_kursi


def kabisat(tahun:int)-> bool:
    hasil = False
    if tahun % 400 == 0:
        hasil = True
    else:
        if tahun % 4 == 0:
            if tahun % 100 != 0:
                hasil = True
            else:
                hasil = False
        else:
            hasil = False
    return hasil
        

def harian(bulan: int, tahun: int)-> int:
    hari = 30
    if bulan == 1 or bulan == 3 or bulan == 5 or bulan == 7 or bulan == 8 or bulan == 10 or bulan == 12:
        hari = 31
    else:
        if bulan == 4 or bulan == 6 or bulan == 9 or bulan == 11:
            hari = 30 
        else:
            if bulan == 2:
                if kabisat(tahun):
                    hari = 29
                else:
                    hari = 28
            else:
                hari = 30 
    return hari


def nextday(tanggal:int, bulan:int , tahun:int ):
    batas_hari = harian(bulan, tahun )
    tanggal = tanggal + 1

    if tanggal > batas_hari:
        tanggal = 1
        bulan = bulan + 1
        if bulan > 12: 
            bulan = 1 
            tahun = tahun + 1
        else:
            tahun = tahun 
    else:
        tanggal = tanggal 
    return tanggal, bulan, tahun 


def nextmenit(waktu_awal:jadwal , tam_h:int , tam_m:int ):
    menit = waktu_awal.menit + tam_m
    jam = waktu_awal.jam + tam_h
    tanggal = waktu_awal.tanggal
    bulan = waktu_awal.bulan 
    tahun = waktu_awal.tahun

    if menit >= 60:
        jam = jam + (menit // 60 )
        menit = menit % 60
    else:
        menit = menit    


    while jam >= 24:
        jam = jam - 24
        tanggal , bulan , tahun = nextday(tanggal, bulan , tahun)

    return jadwal(
    tanggal = tanggal,
    bulan = bulan,
    tahun = tahun,
    jam = jam,
    menit = menit,
)

def pilih_kursi(kursi_tersedia: list[int], max_kursi:int ):
    nomor = 0
    valid = False
    while valid == False:
        nomor = int(input("Masukkan Nomor Kursi Yang Anda Pesan :"))
        if nomor >=1 and nomor <= max_kursi:
            if kursi_tersedia[nomor] == 0:
                kursi_tersedia[nomor] = 1
                valid = True
            else:
                print("Maaf, Kursi Sudah Terisi, Silakan Pilih Kursi lain")
                valid = False
        else:
            print("Maaf, Nomor Kursi Tidak Valid , Masukkan Nomor 1 Sampai 50 ")
        return nomor 


def hitung_kasir(harga_dasar:int, jumlah_tiket:int, member:bool):
    subtotal = harga_dasar * jumlah_tiket
    diskon = 0

    if member:
        if jumlah_tiket >= 3:
            diskon = 15
        else:
            diskon = 10 
    else:
        if jumlah_tiket >= 3:
            diskon = 5
        else:
            diskon = 0 

    nominal = (subtotal * diskon) // 100
    total_bayar = subtotal - nominal

    return subtotal , nominal, total_bayar

nama_pesawat = ""

