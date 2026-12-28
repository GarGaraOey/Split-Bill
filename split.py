#Sistem Split Bill
import time as t

def total_biaya():
  while True:
    biaya = input("Berapa Total Kalian Makan? : ")
    try:
      biaya = int(biaya)
      if biaya < 100000:
        print("Biaya Tidak Memenuhi Syarat Aplikasi")
        continue 
      return biaya
    except ValueError:
      print(f"Biaya {biaya} Tidak Wajar!")

def pembagian():
  anggota = []
  while True:
    pemesan = input("Pemesan (Kosongkan Jika Selesai): ").strip()
    if pemesan in anggota:
      print("Pemesan Sudah ada! Jika Beda orang, Tandai Perbedaan nya!")
      continue
    elif not pemesan.strip():
      break
    else:
      anggota.append(pemesan)

  return anggota

def mode_equality(orang,total):
  bayar = total/len(orang)
  pembayar = {}
  for p in orang:
    pembayar[p] = bayar
  return pembayar

def mode_individual(orang, total):
  masing_bagian = []
  while sum(masing_bagian) < total:
    n = 0
    while n < len(orang):
      o = orang[n]
      try:
        if sum(masing_bagian) == total:
          #print(f"Sekarang Giliran {o} | Ada Yang salah")
          print("Anggota Belum Selesai")
          stop = input("Selesaikan/Ulang? (Let/Space): ").strip()
          if stop == "":
            masing_bagian = []
            n = 0
            break
          else:
            break
          
          break
        bagian = float(input(f"Masukkan Harga Pesanan {o} : "))
        if sum(masing_bagian) + bagian > total:
          print("Nominal Kelebihan!")
        elif bagian < 1000:
          print("Murah amat Lu Beli?")
        else:
          masing_bagian.append(bagian)
          n += 1
          #print(f"Giliran : {o} | Total : {sum(masing_bagian)} | n = {n}")
      except ValueError:
       print("Nominal Tidak Valid")

    
         
  pembayar = {}
  for p,b in zip(orang,masing_bagian):
    pembayar[p] = b

  return pembayar

def mode_proporsion(orang,total):
  masing_proporsi = []
  while True:
    n = 0
    while n < len(orang):
      o = orang[n]
      try:
        proporsi = float(input(f"Masukkan Proporsi {o} : "))
        if sum(masing_proporsi) + proporsi > 100:
          print("Proporsi Kelebihan!")
        elif proporsi < 1:
          print("Proporsi Diluar Batas")
        else:
          masing_proporsi.append(proporsi)
          n += 1
        
      except ValueError:
       print("Proporsi Tidak Valid")
        
    if sum(masing_proporsi) < 100:
      print("Proporsi Ada Yang Kurang")
      masing_proporsi = []
    else:
      break   
  pembayar = {}
  for p,b in zip(orang,masing_proporsi):
    pembayar[p] = (b*total)/100

  return pembayar


def splitBill(mode):
  if mode not in ["1","2","3"]:
    return "Mode Unavailable"
  total = total_biaya()
  pemakan = pembagian()

  if pemakan == []:
    return "Anggota Kosong"

  match mode:
    case "1":
      harga_masing = mode_equality(pemakan,total)
    case "2":
      harga_masing = mode_individual(pemakan,total)
    case "3":
      harga_masing = mode_proporsion(pemakan,total)

  for o,h in harga_masing.items():
    print(f"{o} Membayar : Rp{h:,}")
  return "Thanks For Use My Program"
'''if __name__ == "__main__":
  biaya = total_biaya()
  pemesan = pembagian(3)

  pembayar = mode_proporsion(pemesan)
  for orang,proporsi in pembayar.items():
    bayar = (proporsi * biaya)/100
    print(f"{orang} Membayar Pesanan Seharga : Rp{bayar:,}")'''
    
    