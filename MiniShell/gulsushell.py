import os
import subprocess
import platform
from datetime import datetime

def ana_dongu():
    """Shell'in ana çalışma döngüsü."""

    while True:
        try:

            kullanici = os.getlogin()
            mevcut_dizin = os.getcwd()
            
            istek = input(f"{kullanici}@python-shell:{mevcut_dizin}$ ").strip()
            
            if not istek:
                continue
                
            parcalar = istek.split()
            komut = parcalar[0]

            if komut == "exit": 
                print("Kabuktan çıkılıyor...")
                break
                
            elif komut == "cd":
                try:
                    hedef = parcalar[1] if len(parcalar) > 1 else os.path.expanduser("~")
                    os.chdir(hedef)
                except Exception as e:
                    print(f"Hata: {e}")
                continue

            elif komut == "pwd":
                print(os.getcwd())
                continue
                
            elif komut == "ls": 
                subprocess.run("dir", shell=True)
                continue
                
            elif komut == "date": 
                print(datetime.now().strftime("%a %d.%m.%Y %H:%M:%S"))
                continue
                
            elif komut == "whoami":
                print(os.getlogin())
                continue
                
            elif komut == "df":
                subprocess.run("wmic logicaldisk get size,freespace,caption", shell=True)
                continue
                
            elif komut == "clear":
                subprocess.run("cls", shell=True)
                continue

            if ">" in parcalar:
                idx = parcalar.index(">")
                komut_kismi = " ".join(parcalar[:idx])
                dosya_adi = parcalar[idx+1]
                
                try:
                    with open(dosya_adi, "w") as f:
                        subprocess.run(komut_kismi, shell=True, stdout=f)
                    print(f"Çıktı {dosya_adi} dosyasına kaydedildi.")
                except Exception as e:
                    print(f"Yazma hatası: {e}")
                continue

            if "|" in parcalar:

                subprocess.run(istek, shell=True)
                continue
            
            sonuc = subprocess.run(istek, shell=True)

            if sonuc.returncode != 0:
                print(f"Komut bulunamadı veya hata oluştu: {komut}")

        except KeyboardInterrupt:
            print("\nÇıkmak için 'exit' yazın.")
        except Exception as e:
            print(f"Bir hata oluştu: {e}")

if __name__ == "__main__":
    print("-" * 30)
    print("Gülsu'nun Mini Shell Sistemine Hoş Geldiniz!")
    print("Yardım için 'ls', 'pwd', 'df' yazabilir; çıkış için 'exit' kullanabilirsiniz.")
    print("-" * 30)
    ana_dongu()