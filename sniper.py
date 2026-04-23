import os
from dotenv import load_dotenv
from playwright.sync_api import sync_playwright
import time
from datetime import datetime

# .env dosyasındaki verileri yükle
load_dotenv()

# Verileri değişkenlere ata
KULLANICI_MAIL = os.getenv("USER_EMAIL")
SIFRE = os.getenv("USER_PASSWORD")
HEDEF_OTURUM = "13"

LOGIN_URL = "https://salon.beun.edu.tr/Giris"
BOOKING_URL = "https://salon.beun.edu.tr/Booking"


def log(msg):
    print(f"[{datetime.now().strftime('%H:%M:%S.%f')[:-3]}] {msg}")


def run_sniper():
    with sync_playwright() as p:
        # headless=False kalsın, gözünle gör ama dokunma!
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        # 1. ADIM: ÖN HAZIRLIK (08:28 gibi giriş yapılmış olmalı)
        log("🌐 Giriş ve ısınma turları başlatıldı...")
        page.goto(LOGIN_URL)
        page.fill("#eposta", KULLANICI_MAIL)
        page.fill("#parola", SIFRE)
        page.click("button:has-text('Giriş')")

        # Rezervasyon sayfasına git ve hazırda bekle
        page.goto(BOOKING_URL)
        log("✅ Pusu kuruldu, 08:30:00 bekleniyor...")

        # 2. ADIM: HASSAS ZAMANLAMA (Busy-Wait)
        # 08:29:59.900'de saldırıyı başlatıyoruz (Ağ gecikmesini çalmak için)
        while True:
            now = datetime.now()
            if now.hour == 19 and now.minute == 3 and now.second == 59 and now.microsecond >= 900000:
                break

        log("🚀 !!! SALDIRI BAŞLADI !!!")

        try:
            # Sayfayı komple yenilemek yerine Dropdown tetikleyerek tabloyu çağırıyoruz
            # wait_until='commit' sayesinde HTML iner inmez işleme başlıyoruz
            with page.expect_navigation(wait_until="commit", timeout=5000):
                page.select_option("#selectActivity", value="2")

            log("🔄 Tablo yakalandı, butona kilitleniliyor...")

            # 3. ADIM: NOKTA ATIŞI TIKLAMA
            # Oturum numarasını içeren satırdaki submit butonuna odaklan
            target_btn = page.locator(f"tr:has(td:text-is('{HEDEF_OTURUM}'))").locator("button[type='submit']")

            # attached: Butonun kodda var olması yeterli, görünmesini bekleme!
            target_btn.wait_for(state="attached", timeout=3000)
            target_btn.click(force=True, no_wait_after=True)
            log("🖱️ 'Seç' tıklandı!")

            # 4. ADIM: ONAY MODALINI VUR (Yes/Evet/Tamam)
            yes_btn = page.locator("button:has-text('Yes'), button:has-text('Evet'), button:has-text('Tamam')")
            yes_btn.wait_for(state="attached", timeout=2000)
            yes_btn.click(force=True)

            log("🏆 REZERVASYON TAMAMLANDI! Ödeme ekranını kontrol et.")

        except Exception as e:
            log(f"❌ HATA: {e}")
            page.screenshot(path="yarın_sabah_hata.png")

        # Ödeme için 10 dakika açık tut
        time.sleep(600)
        browser.close()


if __name__ == "__main__":
    run_sniper()