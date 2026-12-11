def gecerliMi(z):
    while True:
        sayi = input(z).strip()
        if sayi in ("0" , "1"):
            return int(sayi) 
        print("Hatali giris sadece 0 veya 1 girmelisiniz.")
 # Burada a ve b değerlerinin hatalı girilmesine karşı kontrol kapısı yaptım.
a = gecerliMi("a  degeri giriniz (0 veya 1): ")
b = gecerliMi("b  degeri giriniz (0  veya 1): ")
def AND(a , b):
    return int(a and b)
def OR(a , b):
    return int(a or b)
def XOR(a , b):
    return int(a ^ b)
def NOT(a):
    return int(not a)
#def NOT2(b):
#   return int(not b)
print("AND:" , AND(a , b))
print("OR:" , OR(a , b))
print("XOR:" , XOR(a , b))
print("NOT a: " , NOT(a))
print("NOT b: " , NOT(b))
#Buraya kadar kullanıcıdan 0 veya 1 değerlerini alıp ve,veya,özel veya,not mantıksal oparetörlerindeki sonuçlara baktım.
def half_adder(a , b):
    toplam = XOR(a,b)
    #XOR kullanma sebebimiz herhangi bir (a,b) çiftinde toplama ile gelen sonuçlarla xor ile gelen sonuçlar aynı olduğu için
    elde = AND(a,b)
    #AND kullanma sebebimiz herhangi bir (a,b) çiftinde toplama ile gelen elde biti ile and ile gelen elde biti aynı olduğu için
    return toplam , elde 
toplam , elde = half_adder(a , b)
print("Toplam biti:" , toplam)
print("Elde biti:" , elde)
# def half_adder_if(a,b):
#     if a!=b:
#         toplam = 1 
#     else :
#         toplam = 0
#     if a==1 and b==1:
#          elde=1 
#     else :
#          elde=0
#     return toplam , elde
# toplam , elde = half_adder_if(a,b)
# print("Toplam biti2:" , toplam)
# print("Elde biti2:" , elde)
#29-41 arasındaki kodlarda da gördüğümüz gibi sonuçlar daima aynı çıkıyor.

def full_adder(a,b,elde_giris):
    toplam1 , elde1 = half_adder(a,b)
    toplam , elde2 = half_adder(toplam1 , elde_giris)
    elde_cikis = OR(elde1,elde2)
    return toplam, elde_cikis

elde_giris = gecerliMi("Gelen elde (0 veya 1): ")
toplam , elde2 = full_adder(a,b,elde_giris)
print("Sayilarin tam toplami: " , toplam)
print("Sayilarin tam toplamindan elde degeri: " , elde2)

# Full adder devresi  

def dort_bitlik_toplama(d,e):
    elde4 = 0
    sonuc = ""
    for i in range (3,-1,-1):
        k = int(d[i])
        m = int(e[i])
        gelen_elde = elde4            # Elde değerini sakladım.
        bit_toplama , elde4 = full_adder(k,m,elde4)
        sonuc = str(bit_toplama) + sonuc         #Sonucun başına ekler.
        print("\nBasamak sayisi: " , 4-i)
        print("Birinci bit: " , k)
        print("Ikinci bit: " , m) 
        print("Gelen elde: " , gelen_elde)
        print("1 hanenin toplam sonucu: " , bit_toplama)
        print("Cikan elde: " , elde4)
    return sonuc , elde4

def gecerliMi4(y):
    while True:
        b4sayi = input(y).strip()
        if len(b4sayi) == 4 and all(bit in "01" for bit in b4sayi):
            return b4sayi
        print("Hatali sayi girisi sayi 4 haneli ve 0 veya 1'den olusmasi gerekiyor.")
#Burada kullanıcının gireceği 4 bitlik sayının sadece o ve 1'den oluşmasını sağladım.
d = gecerliMi4("Sadece 0 ve 1'den oluşan 4 haneli ilk sayiyi giriniz: ")
e = gecerliMi4("Sadece 0 ve 1'den oluşan 4 haneli ikinci sayiyi giriniz: ")
sonuc , elde4 = dort_bitlik_toplama(d,e)
print("\n4 haneli toplamanin sonucu: " , sonuc)
print("Tasma degeri: " , elde4)
      