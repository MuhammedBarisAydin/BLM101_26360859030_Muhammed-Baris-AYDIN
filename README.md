
 Öğrenci Bilgileri
- Ad Soyad: Muhammed Barış AYDIN
- Öğrenci Numarası: 26360859030
- Bölüm: Bilgisayar Mühendisliği
- Ders: Bilgisayar Mühendisliğine Giriş

 Proje Konusu
Sanal Kapılar ile 4-Bit Tam Toplayıcı (Full Adder) Simülatörü

Bu projede, temel mantık kapıları kullanılarak iki adet 4-bit ikilik sayının toplanmasını sağlayan bir simülatör geliştirilmiştir.

Program, Python dilinin hazır toplama operatörünü kullanmadan ikilik toplama işlemini gerçekleştirir. Toplama işlemi, mantık kapıları ve elde (Carry) aktarımı kullanılarak basamak basamak yapılır.

 Kullanılan Teknolojiler
- Python 3
- Mantık kapıları (AND, XOR)
- Half Adder (Yarı Toplayıcı)
- Full Adder (Tam Toplayıcı)
- Ripple-Carry toplama mantığı

 Projenin Çalışma Mantığı

Programın çalışma aşamaları:

1. Kullanıcıdan iki adet 4-bit ikilik sayı alınır.
2. Sayıların bitleri sağdan sola doğru incelenir.
3. Her basamak için Full Adder işlemi gerçekleştirilir.
4. Oluşan elde biti bir sonraki basamağa aktarılır.
5. Tüm basamaklar tamamlandığında toplama sonucu ekrana yazdırılır.
6. Son basamaktan elde oluşursa sonuç 5 bit olarak gösterilir.

Kullanılan Fonksiyonlar

- AND: İki girişin de 1 olması durumunda 1 üretir.
- XOR: İki giriş farklı olduğunda 1 üretir.
- half_adder(a, b): İki bitin toplamını ve elde bitini hesaplar.
- full_adder(a, b, cin): İki bit ve elde girişini kullanarak toplam ve yeni elde bitini hesaplar.

 Örnek Çalışma

Giriş:
- Birinci sayı: `1011`
- İkinci sayı: `0110`

Çıkış:
- Toplam: `10001`

Bu örnekte iki ikilik sayı, basamaklar arasında elde aktarımı yapılarak toplanır.

 Programın Çalıştırılması

Bilgisayarınızda Python 3 kurulu olmalıdır.

1. Proje dosyasını bilgisayarınıza indirin.
2. Terminal veya komut satırını açın.
3. Proje dosyasının bulunduğu klasöre gidin.
