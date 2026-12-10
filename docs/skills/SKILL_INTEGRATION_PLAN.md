# SKILL_INTEGRATION_PLAN.md

## Kısıt
Artifact dosya sınırı 512, şu an 511 dolu. Bu yüzden her yetenek için ayrı png/webp EKLENMEZ. Ham ChatGPT görselleri `assets_src/skills/` (git, artifact dışı) içinde tutulur; oyuna girecek paketler:
- `a/sk/ik.webp` — 15 yeni ikon, 160×160 hücre grid (4×4) → 1 dosya
- `a/sk/<id>.webp` — yetenek başına TEK atlas: sheetler dikey yığın (1024 × 512·N), 15 dosya
- `a/sk/cast.webp` — 3 cast sheet birleşik; `a/sk/st.webp` — 6 durum efekti birleşik
Toplam yeni artifact dosyası: 17. Önce eski 19 `bk_*.webp` ikonu tek `a/sk/ik0.webp` gridine birleştirilip 18 slot boşaltılır (kod `SKI(k)` çizim yardımcısı ile).

## Atlas formatı
Hücre 256×256, 4×2, 8 kare, 12 fps (loop: charge/projectile/loop/persistent; once: release/impact/activation/end). Siyah arka plan → alpha = clip((max(r,g,b)-18)/90), un-premultiply; blend `lighter` (kül/duman/kaya parçaları gereken yerde `source-over`). Kare ankoru = hücre merkezi (pivot 0.5,0.5; projectile için baş sağda).

## Motor işi (sırasıyla)
1. `NOSK` bayrağı `false`; NAR modunda genel yetenek çubuğu açılır, Kan İmparatorluğu ayrı buton olarak kalır (`NSKL` dokunulmaz).
2. `SKS` kataloğuna 15 kayıt eklenir (database.json → `m,cd,r,c:'all'`); `SKFX[id]` tablosu: `{atlas, parts:[{row,frames,fps,loop,blend,anchor,scale}]}`.
3. `skFxPlay(id,part,x,y,opts)`: havuzlu (en çok 24 aktif efekt, 8 projectile); kare hesabı `floor(t*fps)%n`; bittiğinde havuza döner.
4. Cast: hero sprite cast sheet (277 hücre) → `narCast(kind)` kilitli süre `cast` ms; spawn noktası cast bölümünde yazan oran.
5. Hasar anı: A=projectile varışı, B=tick/çarpışma, C/D=cast sonu. Mevcut `castSk` hasar yolu aynen kullanılır (BKM, kritik, boss kuralı).
6. Durum efektleri: düşmana `E.st={freeze,poison,burn,stun,slow,defbreak}` bayrakları → `st.webp` döngüsü; tick hasarı mevcut dot sistemi.
7. Otomatik kullanım: mevcut OTO düğmesi, hazır olan en yüksek nadirlik sırası.
8. Temizlik: dunExit/ölüm/sahne değişiminde havuz boşaltılır.

## Mobil performans
Aynı anda en çok 24 efekt, projectile ≤8, atlas ilk kullanımda lazy-load + `sw.js` önbellek listesi, hücre ölçeği KH() ile; düşük cihazda B efekt kare hızı 8 fps.

## Üretim akışı (ChatGPT, tarayıcı)
Her prompt ayrı sohbet satırında; çıktı indirilir → 2:1 kırp → 1024×512 → hücre ortalama (python) → atlas birleştir → önizleme sayfasında doğrula → oyuna koy → test → sürüm.
