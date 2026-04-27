import docker
import time
from datetime import datetime

client = docker.from_env()

def start_atlas_autonomous_monitor(container_name, idle_threshold_mb=45):
    print(f"\n--- 🌍 ATLAS Otonom Enerji Koruyucu Devrede ---")
    print(f"Hedef: {container_name}")
    print(f"Dondurma Eşiği: {idle_threshold_mb} MB altı")
    print("----------------------------------------------\n")
    
    try:
        container = client.containers.get(container_name)
        
        while True:
            # 1. Veriyi Çek
            stats = container.stats(stream=False)
            ram_usage = stats.get('memory_stats', {}).get('usage', 0)
            if ram_usage < 1000:
                ram_usage = stats.get('memory_stats', {}).get('stats', {}).get('active_anon', 0)
            
            ram_mb = ram_usage / (1024 * 1024)
            simdi = datetime.now().strftime("%H:%M:%S")

            # 2. Karar Mekanizması (Aksiyon Alma)
            if ram_mb < idle_threshold_mb and container.status == 'running':
                print(f"\n[ATLAS - {simdi}] ⚠️ DÜŞÜK KULLANIM TESPİT EDİLDİ: {ram_mb:.2f} MB")
                print(f"[ATLAS] Enerji tasarrufu için '{container_name}' donduruluyor (PAUSE)...")
                
                container.pause() # İŞTE OTONOM AKSİYON BURASI!
                
                with open("atlas_log.txt", "a") as f:
                    f.write(f"{simdi} - AKSİYON: Konteynır donduruldu (RAM: {ram_mb:.2f} MB)\n")
                
                print("[ATLAS] İşlem tamam. Sistem beklemede. ✅")
                break # Konteynır donduğu için döngüden çıkıyoruz

            else:
                print(f"\r[{simdi}] Mevcut Yük: {ram_mb:.2f} MB - Durum: Aktif/Verimli          ", end="", flush=True)
            
            time.sleep(3)
            
    except KeyboardInterrupt:
        print("\n\n--- ATLAS Manuel Olarak Durduruldu. ---")
    except Exception as e:
        print(f"\nATLAS Hatası: {e}")

# Test için: Eğer mevcut RAM 43 MB ise, eşiği 45 yapalım ki anında aksiyonu görelim
start_atlas_autonomous_monitor('anka_core', idle_threshold_mb=45)