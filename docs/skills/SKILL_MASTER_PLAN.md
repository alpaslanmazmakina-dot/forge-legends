# SKILL_MASTER_PLAN.md

## 1. Mevcut sistemin analizi (kod: kivilcim/index.html)
- Genel yetenek kataloğu `SKS` (19 yetenek, `c:'all'`), nadirlik 0-6: Normal, Üstün, Kaliteli, Nadir, Olağanüstü, Efsanevi, Ölümsüz. Renkler `SKC`, hasar çarpanı `SKOW`.
- Hasar formülü `BKM(b,l)=b*(1+0.12*(lv-1))`; seviye üst sınırı `SKMAX=30`; kopya birleştirme `S.skills[k].copies`.
- Slotlar: 3 set, set başına en çok 5 yetenek; OTO düğmesi `S.autoSk`; beklemeler `cd` alanı (6-30 sn).
- **Vampir Lordu (NAR) modunda genel yetenekler şu an kapalı:** `NOSK=true` ("yetenekler geçici kapalı"). Tek aktif sınıf yeteneği **Kan İmparatorluğu** (`giant`). Bu plan genel yetenekleri geri açar; Kan İmparatorluğu ve diğer sınıf yetenekleri (`CACT`, `NSKL`) AYRI kalır.
- 17 yeteneğin ikonu `a/i/bk_*.webp` (160x160) olarak mevcut; `sprout` ve `haste` emoji kullanıyor. Efektler eski atlas `a/fx/*` (`FXM` tablosu) ile çiziliyor.
- Boss/dungeon: dungeon boss savaşında da yetenekler çalışır; boss için boss-damga kuralları aşağıda.
- **Karakter sprite standardı:** vampir 277×277 hücre. Efekt atlas standardı: 1024×512, 4×2, 256 hücre, siyah arka plan, additive.

## 2. Kararlar
- 19 mevcut yetenek KORUNUR (görseller yeniden üretilmez). Yalnızca eksik kategorileri dolduran **15 yeni yetenek** eklenir. Toplam **34 yetenek**.
- Mevcut atlaslar yeniden kullanılır: `cin_fb.webp` (Ateş Topu uçuş+isabet), `cin_met.webp` (Meteor Yağmuru düşüş+isabet).
- Her yeteneğin kendi rengi/şekli vardır; yalnızca renk değişimi YOK (ör. Buz Mızrağı kristal mızrak, Ateş Topu kuyruklu küre).

## 3. Kategori dağılımı (toplam 34)

| Kategori | Mevcut | Yeni | Toplam |
|---|---|---|---|
| A — Tek hedefli saldırı | 5 | 5 | 10 |
| B — Alan etkili saldırı (AOE) | 4 | 4 | 8 |
| C — Self buff | 4 | 2 | 6 |
| D — Savunma / iyileştirme | 2 | 4 | 6 |
| E — Kontrol / zayıflatma | 4 | 0 | 4 |

Not: mevcut yeteneklerin kategorisi etkilerine göre atanmıştır (ör. `thorn` = yavaşlatan tuzak → E). Mevcut `fog`, `pearl`, `icef` E kategorisinin kontrol yeteneklerini karşılıyor; bu yüzden E için yeni yetenek yerine **6 durum efekti** (donma, zehir, yanma, sersemletme, yavaşlama, savunma kırma) üretilir.

## 4. Yeni yetenekler

| ID | Ad | Kat. | Nadirlik | Element | Bekleme | Katsayı | Hedef | Ek etki |
|---|---|---|---|---|---|---|---|---|
| fireball | Ateş Topu | A | Üstün | fire | 10 sn | 4.5 | 1 | Yanma: 3 sn, saniyede %12 hasar |
| ice_lance | Buz Mızrağı | A | Kaliteli | ice | 11 sn | 6.6 | 1 | Yavaşlatma %30, 2 sn |
| thunder_strike | Yıldırım Darbesi | A | Nadir | bolt | 14 sn | 9.1 | 1 | Sersemletme 1 sn |
| shadow_orb | Karanlık Enerji Küresi | A | Olağanüstü | dark | 13 sn | 11.0 | 1 | Savunma azaltma %15, 4 sn |
| holy_ray | Kutsal Işın | A | Efsanevi | holy | 17 sn | 17.9 | 1 | Boss üzerinde +%15 hasar (Kutsal damga) |
| meteor_rain | Meteor Yağmuru | B | Olağanüstü | fire | 18 sn | 12.2 | 5 | Yanma 3 sn |
| blizzard | Buz Fırtınası | B | Nadir | ice | 16 sn | 8.3 | 5 | Yavaşlatma %35, 3 sn |
| toxic_cloud | Zehir Bulutu | B | Kaliteli | poison | 15 sn | 7.2 | 5 | Zehir: 5 sn, saniyede %10 |
| void_vortex | Karanlık Girdap | B | Efsanevi | dark | 22 sn | 18.5 | 5 | Düşmanları merkeze çeker, sersemletme 0.5 sn |
| berserk_mode | Öfke Modu | C | Olağanüstü | blood | 24 sn | — | self | Saldırı gücü +%35, saldırı hızı +%20, 8 sn |
| crit_focus | Kritik Odak | C | Nadir | bolt | 20 sn | — | self | Kritik şansı +%20, kritik hasarı +%30, 8 sn |
| mana_shield | Büyülü Kalkan | D | Kaliteli | arcane | 22 sn | — | self | Maksimum canın %25'i kadar kalkan, 6 sn |
| heal_light | Şifa Işığı | D | Üstün | holy | 18 sn | — | self | Anında maksimum canın %20'sini yeniler |
| regen_bloom | Yenilenme Çiçeği | D | Nadir | nature | 26 sn | — | self | 8 sn boyunca saniyede maks. canın %4'ü |
| divine_aegis | İlahi Siper | D | Ölümsüz | holy | 40 sn | — | self | 3 sn dokunulmazlık, ardından 5 sn %30 hasar azaltma |

## 5. Denge kuralı
Mevcut tablodan çıkarılan saniye başı hasar katsayısı (A: tek hedef; B: hedef başı ×0.8, en çok 5 hedef): Normal 0.37, Üstün 0.45, Kaliteli 0.6, Nadir 0.65, Olağanüstü 0.85, Efsanevi 1.05, Ölümsüz 1.2. Yeni yeteneğin `m` değeri = `pps(r) × cd`. Böylece nadirlik ve bekleme mevcut yeteneklerle aynı eğride kalır.

## 6. Boss / PvP
- Boss: tüm hasar yetenekleri tam çalışır; sersemletme 0.5× süre, çekme (Girdap) uygulanmaz, Kutsal damga +%15 yerine +%10.
- PvP: kontrol süreleri %50, iyileştirme %70, dokunulmazlık 2 sn ile sınırlı.

## 7. Toplam rakamlar
- Yetenek: **34** (19 mevcut + 15 yeni)
- Üretilecek görsel: **75 yeni yetenek görseli + 9 ortak görsel (3 cast + 6 durum) = 84** (mevcut atlaslarla karşılanan 4 görsel çıkarıldı)
- Opsiyonel ön izleme: 15×2 = 30 (görsel onay içindir, oyunda kullanılmaz)
