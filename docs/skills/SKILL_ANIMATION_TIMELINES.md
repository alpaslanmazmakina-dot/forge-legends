# SKILL_ANIMATION_TIMELINES.md

Süreler milisaniye; t=0 tuşa basış/otomatik kullanım anı. Hasar yalnız isabet/tick anında uygulanır. Kullanım sırasında hero.cast kilidi; normal saldırı kesilir (iptal kuralı: ölüm/sersemleme animasyonu iptal eder).

## Ateş Topu (`fireball`) — cast 500 ms

- 0–175: hazırlık (cast sheet kare 1-2), karakter eli açılır
- 175–400: charge VFX (8 kare, 12 fps) elde
- 400: release VFX + projectile spawn (el çıkış noktası)
- 500–1120: projectile hedefe uçar (sabit hız ~300 birim/sn)
- 1120: **hasar uygulanır** (1 vuruş, vuruşlar arası 120 ms), impact VFX başlar, düşman hurt animasyonu + flash
- +450: impact sönümü, duman; efekt temizlenir
- 1420: karakter idle'a döner
- Ek etki: Yanma: 3 sn, saniyede %12 hasar

## Buz Mızrağı (`ice_lance`) — cast 450 ms

- 0–157: hazırlık (cast sheet kare 1-2), karakter eli açılır
- 157–360: charge VFX (8 kare, 12 fps) elde
- 360: release VFX + projectile spawn (el çıkış noktası)
- 450–1070: projectile hedefe uçar (sabit hız ~300 birim/sn)
- 1070: **hasar uygulanır** (1 vuruş, vuruşlar arası 120 ms), impact VFX başlar, düşman hurt animasyonu + flash
- +450: impact sönümü, duman; efekt temizlenir
- 1370: karakter idle'a döner
- Ek etki: Yavaşlatma %30, 2 sn

## Yıldırım Darbesi (`thunder_strike`) — cast 600 ms

- 0–210: hazırlık (cast sheet kare 1-2), karakter eli açılır
- 210–480: charge VFX (8 kare, 12 fps) elde
- 480: release VFX + projectile spawn (el çıkış noktası)
- 600–720: projectile hedefe uçar (gökten düşer)
- 720: **hasar uygulanır** (1 vuruş, vuruşlar arası 120 ms), impact VFX başlar, düşman hurt animasyonu + flash
- +450: impact sönümü, duman; efekt temizlenir
- 1020: karakter idle'a döner
- Ek etki: Sersemletme 1 sn

## Karanlık Enerji Küresi (`shadow_orb`) — cast 550 ms

- 0–192: hazırlık (cast sheet kare 1-2), karakter eli açılır
- 192–440: charge VFX (8 kare, 12 fps) elde
- 440: release VFX + projectile spawn (el çıkış noktası)
- 550–1170: projectile hedefe uçar (sabit hız ~300 birim/sn)
- 1170: **hasar uygulanır** (2 vuruş, vuruşlar arası 120 ms), impact VFX başlar, düşman hurt animasyonu + flash
- +450: impact sönümü, duman; efekt temizlenir
- 1470: karakter idle'a döner
- Ek etki: Savunma azaltma %15, 4 sn

## Kutsal Işın (`holy_ray`) — cast 700 ms

- 0–244: hazırlık (cast sheet kare 1-2), karakter eli açılır
- 244–560: charge VFX (8 kare, 12 fps) elde
- 560: release VFX + projectile spawn (el çıkış noktası)
- 700–1320: projectile hedefe uçar (sabit hız ~300 birim/sn)
- 1320: **hasar uygulanır** (3 vuruş, vuruşlar arası 120 ms), impact VFX başlar, düşman hurt animasyonu + flash
- +450: impact sönümü, duman; efekt temizlenir
- 1620: karakter idle'a döner
- Ek etki: Boss üzerinde +%15 hasar (Kutsal damga)

## Meteor Yağmuru (`meteor_rain`) — cast 700 ms

- 0–280: hazırlık + yere vurma/kaldırma cast
- 280: ground warning çemberi belirir (400 ms içinde dolar)
- 680: ana efekt başlar (meteorlar 150 ms arayla düşer)
- Hasar: 4 vuruş, her meteor çarpışında
- Alan: genişlik 120, yükseklik 60 oyun birimi (KH() = karakter boyu/110 tabanlı), hedef sayısı ≤5
- Bitiş: dissolve 400 ms, efektler temizlenir, karakter idle
- Ek etki: Yanma 3 sn

## Buz Fırtınası (`blizzard`) — cast 650 ms

- 0–260: hazırlık + yere vurma/kaldırma cast
- 260: ground warning çemberi belirir (400 ms içinde dolar)
- 660: ana efekt başlar (alan açılır)
- Hasar: 5 vuruş, her 300 ms tick
- Alan: genişlik 120, yükseklik 60 oyun birimi (KH() = karakter boyu/110 tabanlı), hedef sayısı ≤5
- Bitiş: dissolve 400 ms, efektler temizlenir, karakter idle
- Ek etki: Yavaşlatma %35, 3 sn

## Zehir Bulutu (`toxic_cloud`) — cast 600 ms

- 0–240: hazırlık + yere vurma/kaldırma cast
- 240: ground warning çemberi belirir (400 ms içinde dolar)
- 640: ana efekt başlar (alan açılır)
- Hasar: 6 vuruş, her 300 ms tick
- Alan: genişlik 120, yükseklik 60 oyun birimi (KH() = karakter boyu/110 tabanlı), hedef sayısı ≤5
- Bitiş: dissolve 400 ms, efektler temizlenir, karakter idle
- Ek etki: Zehir: 5 sn, saniyede %10

## Karanlık Girdap (`void_vortex`) — cast 800 ms

- 0–320: hazırlık + yere vurma/kaldırma cast
- 320: ground warning çemberi belirir (400 ms içinde dolar)
- 720: ana efekt başlar (alan açılır)
- Hasar: 6 vuruş, her 300 ms tick
- Alan: genişlik 120, yükseklik 60 oyun birimi (KH() = karakter boyu/110 tabanlı), hedef sayısı ≤5
- Bitiş: dissolve 400 ms, efektler temizlenir, karakter idle
- Ek etki: Düşmanları merkeze çeker, sersemletme 0.5 sn

## Öfke Modu (`berserk_mode`) — cast 450 ms

- 0–450: cast_raise (kare 1-5), ayak altında magic circle (activation kare 1-2)
- 270: activation patlaması (kare 3-8)
- 450: etki uygulanır; loop_back + loop_front süre boyunca döngü
- Süre bitiminden 300 ms önce loop flicker, bitişte end VFX (8 kare)
- Etki: Saldırı gücü +%35, saldırı hızı +%20, 8 sn

## Kritik Odak (`crit_focus`) — cast 400 ms

- 0–400: cast_raise (kare 1-5), ayak altında magic circle (activation kare 1-2)
- 240: activation patlaması (kare 3-8)
- 400: etki uygulanır; loop_back + loop_front süre boyunca döngü
- Süre bitiminden 300 ms önce loop flicker, bitişte end VFX (8 kare)
- Etki: Kritik şansı +%20, kritik hasarı +%30, 8 sn

## Büyülü Kalkan (`mana_shield`) — cast 450 ms

- 0–450: cast_raise (kare 1-5), ayak altında magic circle (activation kare 1-2)
- 270: activation patlaması (kare 3-8)
- 450: etki uygulanır; loop_back + loop_front süre boyunca döngü
- Süre bitiminden 300 ms önce loop flicker, bitişte end VFX (8 kare)
- Etki: Maksimum canın %25'i kadar kalkan, 6 sn

## Şifa Işığı (`heal_light`) — cast 500 ms

- 0–500: cast_raise (kare 1-5), ayak altında magic circle (activation kare 1-2)
- 300: activation patlaması (kare 3-8)
- 500: etki uygulanır; loop_back + loop_front süre boyunca döngü
- Süre bitiminden 300 ms önce loop flicker, bitişte end VFX (8 kare)
- Etki: Anında maksimum canın %20'sini yeniler

## Yenilenme Çiçeği (`regen_bloom`) — cast 500 ms

- 0–500: cast_raise (kare 1-5), ayak altında magic circle (activation kare 1-2)
- 300: activation patlaması (kare 3-8)
- 500: etki uygulanır; loop_back + loop_front süre boyunca döngü
- Süre bitiminden 300 ms önce loop flicker, bitişte end VFX (8 kare)
- Etki: 8 sn boyunca saniyede maks. canın %4'ü

## İlahi Siper (`divine_aegis`) — cast 600 ms

- 0–600: cast_raise (kare 1-5), ayak altında magic circle (activation kare 1-2)
- 360: activation patlaması (kare 3-8)
- 600: etki uygulanır; loop_back + loop_front süre boyunca döngü
- Süre bitiminden 300 ms önce loop flicker, bitişte end VFX (8 kare)
- Etki: 3 sn dokunulmazlık, ardından 5 sn %30 hasar azaltma
