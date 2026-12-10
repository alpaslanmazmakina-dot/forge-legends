# SKILL_IMAGE_PROMPTS.md

Her prompt bağımsızdır; doğrudan ChatGPT'ye yapıştırılabilir. Efektler **siyah #000000** (additive), karakter animasyonu **magenta #FF00FF**. ChatGPT piksel ölçüsünü tam vermezse: görseli 2:1 kırp, 1024x512'ye ölçekle, 256x256 hücrelere böl, her hücrenin içeriğini kendi merkezine hizala (oyunda yapılacak işlem: alpha = clip((max(r,g,b)-18)/90), renk un-premultiply).

## Üretim sırası (yetenek başına)
1. Ikon → 2. Charge → 3. Release → 4. Projectile / Area → 5. Impact → 6. (aktivasyon/loop/end buff'larda)

## Ortak: Vampir Lordu cast animasyonları (3 görsel)

**Gerekli referans:** vampir karakterin mevcut sprite sheet görseli ChatGPT'ye referans olarak eklenmeli (yüzü, saçı, pelerini DEĞİŞMEYECEK).

### SHARED-CAST-1 `cast_single.png` (tek el fırlatma, 6 kare)
```
Using the attached reference sprite of the vampire lord character (do NOT redesign: same face, white hair, red cape, outfit, accessories and body proportions), create a sprite sheet of a CAST animation: 6 frames in 3 columns x 2 rows, each cell exactly 277x277 px (total 831x554), pure magenta #FF00FF background, character facing RIGHT, same scale and same ground line in every frame. Frame 1 idle ready, frame 2 right hand raises, frame 3 hand fully raised palm open with body leaning back, frame 4 strong thrust forward with open palm, frame 5 follow-through arm extended, frame 6 recovering to idle. No magic effects, no energy balls, no glow drawn: only the character. No text, no grid lines.
```

Efekt çıkış noktası (spawn): karakter hücresinde x=%78, y=%42 (açık avuç).

### SHARED-CAST-2 `cast_raise.png` (iki el yukarı, buff/heal, 8 kare)
```
Using the attached reference sprite of the vampire lord character (do NOT redesign anything), create a sprite sheet of a BUFF/PRAYER animation: 8 frames in 4 columns x 2 rows, each cell exactly 277x277 px (total 1108x554), pure magenta #FF00FF background, facing RIGHT, same scale and ground line. Frames: 1 idle, 2 knees bend slightly, 3 both arms start rising, 4 arms raised above head, 5 arms fully up with chest forward, 6 hold pose, 7 arms come down, 8 back to idle. No effects drawn, only the character. No text, no grid lines.
```

Efekt noktası: karakterin ayakları (x=%50,y=%92) ve gövde merkezi (x=%50,y=%55).

### SHARED-CAST-3 `cast_slam.png` (yere vurma, AOE, 6 kare)
```
Using the attached reference sprite of the vampire lord character (do NOT redesign anything), create a sprite sheet of a GROUND-SLAM CAST animation: 6 frames in 3 columns x 2 rows, each cell exactly 277x277 px (total 831x554), pure magenta #FF00FF background, facing RIGHT, same scale and ground line. Frames: 1 idle, 2 crouch with one hand drawn back, 3 jump slightly with both arms up, 4 landing with fist/hand hitting the ground, 5 hold crouched, 6 stand up to idle. No effects drawn, only the character. No text, no grid lines.
```

## Ortak: Durum (debuff) efektleri — düşman üstünde (6 görsel)

### STATUS-FREEZE `status_freeze_vfx.png` — Donma
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: STATUS effect 'Donma' shown on top of an enemy (no enemy drawn, leave the center mostly empty as a tall oval): ice cyan frost shell with icicles forming on the body outline. Frames 1-2 start (effect appears), frames 3-6 seamless loop, frames 7-8 end (effect vanishes). Vivid saturated colors, light-based, additive blending. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### STATUS-POISON `status_poison_vfx.png` — Zehirlenme
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: STATUS effect 'Zehirlenme' shown on top of an enemy (no enemy drawn, leave the center mostly empty as a tall oval): green toxic bubbles rising with dripping poison drops. Frames 1-2 start (effect appears), frames 3-6 seamless loop, frames 7-8 end (effect vanishes). Vivid saturated colors, light-based, additive blending. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### STATUS-BURN `status_burn_vfx.png` — Yanma
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: STATUS effect 'Yanma' shown on top of an enemy (no enemy drawn, leave the center mostly empty as a tall oval): small orange flames licking upward with embers. Frames 1-2 start (effect appears), frames 3-6 seamless loop, frames 7-8 end (effect vanishes). Vivid saturated colors, light-based, additive blending. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### STATUS-STUN `status_stun_vfx.png` — Sersemletme
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: STATUS effect 'Sersemletme' shown on top of an enemy (no enemy drawn, leave the center mostly empty as a tall oval): golden stars and small lightning circling above the head. Frames 1-2 start (effect appears), frames 3-6 seamless loop, frames 7-8 end (effect vanishes). Vivid saturated colors, light-based, additive blending. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### STATUS-SLOW `status_slow_vfx.png` — Yavaşlama
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: STATUS effect 'Yavaşlama' shown on top of an enemy (no enemy drawn, leave the center mostly empty as a tall oval): blue-purple heavy chains of time ripples and a slow clock swirl. Frames 1-2 start (effect appears), frames 3-6 seamless loop, frames 7-8 end (effect vanishes). Vivid saturated colors, light-based, additive blending. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### STATUS-DEFBREAK `status_defbreak_vfx.png` — Savunma Kırılması
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: STATUS effect 'Savunma Kırılması' shown on top of an enemy (no enemy drawn, leave the center mostly empty as a tall oval): cracking orange-white shield shards breaking apart. Frames 1-2 start (effect appears), frames 3-6 seamless loop, frames 7-8 end (effect vanishes). Vivid saturated colors, light-based, additive blending. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

## Ateş Topu (`fireball`) — Tek hedefli saldırı · Üstün

### FIREBALL-ICON `fireball_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a fat round comet-like fireball, flame tail streaming behind, embers. Palette: orange-red fire ball with a white-yellow core and a faint blue-purple edge flame. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### FIREBALL-CHARGE `fireball_charge_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: CHARGE effect of the skill 'Fireball' that gathers in the caster's raised hand (a fat round comet-like fireball, flame tail streaming behind, embers). Palette: orange-red fire ball with a white-yellow core and a faint blue-purple edge flame. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### FIREBALL-RELEASE `fireball_release_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: RELEASE / CAST burst of 'Fireball' at the moment it leaves the caster's hand. Palette: orange-red fire ball with a white-yellow core and a faint blue-purple edge flame. Frame 1 bright flash point, frame 2 expanding shock ring, frame 3 energy burst with streaks, frame 4 particles flying outward, frame 5 fading ring, frame 6 drifting sparks, frame 7 faint glow, frame 8 almost gone. Light-based effect for additive blending, no character, no hand. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### FIREBALL-PROJECTILE `fireball_projectile_vfx.png`
**ÜRETME — mevcut dosya kullanılacak:** a/fx/cin_fb.webp satır 1 (mevcut) — yeniden üretme

### FIREBALL-IMPACT `fireball_impact_vfx.png`
**ÜRETME — mevcut dosya kullanılacak:** a/fx/cin_fb.webp satır 2 (mevcut) — yeniden üretme

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Fireball' at a monster on the right, the effect at maximum power: a fat round comet-like fireball, flame tail streaming behind, embers, palette orange-red fire ball with a white-yellow core and a faint blue-purple edge flame. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Fireball' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette orange-red fire ball with a white-yellow core and a faint blue-purple edge flame.
```

## Buz Mızrağı (`ice_lance`) — Tek hedefli saldırı · Kaliteli

### ICE_LANCE-ICON `ice_lance_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a long crystalline ice spear with spiral frost trail. Palette: icy cyan and white with deep blue edges and frost sparkles. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### ICE_LANCE-CHARGE `ice_lance_charge_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: CHARGE effect of the skill 'Ice Lance' that gathers in the caster's raised hand (a long crystalline ice spear with spiral frost trail). Palette: icy cyan and white with deep blue edges and frost sparkles. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### ICE_LANCE-RELEASE `ice_lance_release_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: RELEASE / CAST burst of 'Ice Lance' at the moment it leaves the caster's hand. Palette: icy cyan and white with deep blue edges and frost sparkles. Frame 1 bright flash point, frame 2 expanding shock ring, frame 3 energy burst with streaks, frame 4 particles flying outward, frame 5 fading ring, frame 6 drifting sparks, frame 7 faint glow, frame 8 almost gone. Light-based effect for additive blending, no character, no hand. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### ICE_LANCE-PROJECTILE `ice_lance_projectile_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: PROJECTILE loop of 'Ice Lance' (a long crystalline ice spear with spiral frost trail) flying to the RIGHT: head on the right side of each cell, tail streaming to the LEFT. Palette: icy cyan and white with deep blue edges and frost sparkles. The projectile stays at the exact same center point and scale in all 8 cells; only its internal animation changes (flicker, rotating details, trailing sparks, flame/crystal/energy shimmer). Seamless loop where frame 8 flows into frame 1. Light-based, additive blending friendly. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### ICE_LANCE-IMPACT `ice_lance_impact_vfx.png` (1024x512 veya 1024x768, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: IMPACT / HIT effect of 'Ice Lance' on an enemy (no enemy drawn). Palette: icy cyan and white with deep blue edges and frost sparkles. Frame 1 first contact flash, frame 2 main explosion burst, frame 3 largest bloom with shock wave ring, frame 4 element particles flying out, frame 5 dissipating energy with smoke/residue, frame 6 fading ring, frame 7 faint sparks, frame 8 almost empty. Centered on the ground-hit point. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Ice Lance' at a monster on the right, the effect at maximum power: a long crystalline ice spear with spiral frost trail, palette icy cyan and white with deep blue edges and frost sparkles. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Ice Lance' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette icy cyan and white with deep blue edges and frost sparkles.
```

## Yıldırım Darbesi (`thunder_strike`) — Tek hedefli saldırı · Nadir

### THUNDER_STRIKE-ICON `thunder_strike_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a thick jagged lightning bolt falling from the sky onto one target. Palette: electric yellow and white with violet arcs. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### THUNDER_STRIKE-CHARGE `thunder_strike_charge_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: CHARGE effect of the skill 'Thunder Strike' that gathers in the caster's raised hand (a thick jagged lightning bolt falling from the sky onto one target). Palette: electric yellow and white with violet arcs. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### THUNDER_STRIKE-RELEASE `thunder_strike_release_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: RELEASE / CAST burst of 'Thunder Strike' at the moment it leaves the caster's hand. Palette: electric yellow and white with violet arcs. Frame 1 bright flash point, frame 2 expanding shock ring, frame 3 energy burst with streaks, frame 4 particles flying outward, frame 5 fading ring, frame 6 drifting sparks, frame 7 faint glow, frame 8 almost gone. Light-based effect for additive blending, no character, no hand. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### THUNDER_STRIKE-PROJECTILE `thunder_strike_projectile_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: PROJECTILE loop of 'Thunder Strike' (a thick jagged lightning bolt falling from the sky onto one target) flying to the RIGHT: head on the right side of each cell, tail streaming to the LEFT. Palette: electric yellow and white with violet arcs. The projectile stays at the exact same center point and scale in all 8 cells; only its internal animation changes (flicker, rotating details, trailing sparks, flame/crystal/energy shimmer). Seamless loop where frame 8 flows into frame 1. Light-based, additive blending friendly. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### THUNDER_STRIKE-IMPACT `thunder_strike_impact_vfx.png` (1024x512 veya 1024x768, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: IMPACT / HIT effect of 'Thunder Strike' on an enemy (no enemy drawn). Palette: electric yellow and white with violet arcs. Frame 1 first contact flash, frame 2 main explosion burst, frame 3 largest bloom with shock wave ring, frame 4 element particles flying out, frame 5 dissipating energy with smoke/residue, frame 6 fading ring, frame 7 faint sparks, frame 8 almost empty. Centered on the ground-hit point. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Thunder Strike' at a monster on the right, the effect at maximum power: a thick jagged lightning bolt falling from the sky onto one target, palette electric yellow and white with violet arcs. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Thunder Strike' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette electric yellow and white with violet arcs.
```

## Karanlık Enerji Küresi (`shadow_orb`) — Tek hedefli saldırı · Olağanüstü

### SHADOW_ORB-ICON `shadow_orb_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a swirling dark energy sphere with orbiting wisps and tiny skull-less spirit sparks. Palette: deep purple and magenta with black core and pink rim light. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### SHADOW_ORB-CHARGE `shadow_orb_charge_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: CHARGE effect of the skill 'Shadow Orb' that gathers in the caster's raised hand (a swirling dark energy sphere with orbiting wisps and tiny skull-less spirit sparks). Palette: deep purple and magenta with black core and pink rim light. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### SHADOW_ORB-RELEASE `shadow_orb_release_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: RELEASE / CAST burst of 'Shadow Orb' at the moment it leaves the caster's hand. Palette: deep purple and magenta with black core and pink rim light. Frame 1 bright flash point, frame 2 expanding shock ring, frame 3 energy burst with streaks, frame 4 particles flying outward, frame 5 fading ring, frame 6 drifting sparks, frame 7 faint glow, frame 8 almost gone. Light-based effect for additive blending, no character, no hand. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### SHADOW_ORB-PROJECTILE `shadow_orb_projectile_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: PROJECTILE loop of 'Shadow Orb' (a swirling dark energy sphere with orbiting wisps and tiny skull-less spirit sparks) flying to the RIGHT: head on the right side of each cell, tail streaming to the LEFT. Palette: deep purple and magenta with black core and pink rim light. The projectile stays at the exact same center point and scale in all 8 cells; only its internal animation changes (flicker, rotating details, trailing sparks, flame/crystal/energy shimmer). Seamless loop where frame 8 flows into frame 1. Light-based, additive blending friendly. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### SHADOW_ORB-IMPACT `shadow_orb_impact_vfx.png` (1024x512 veya 1024x768, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: IMPACT / HIT effect of 'Shadow Orb' on an enemy (no enemy drawn). Palette: deep purple and magenta with black core and pink rim light. Frame 1 first contact flash, frame 2 main explosion burst, frame 3 largest bloom with shock wave ring, frame 4 element particles flying out, frame 5 dissipating energy with smoke/residue, frame 6 fading ring, frame 7 faint sparks, frame 8 almost empty. Centered on the ground-hit point. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Shadow Orb' at a monster on the right, the effect at maximum power: a swirling dark energy sphere with orbiting wisps and tiny skull-less spirit sparks, palette deep purple and magenta with black core and pink rim light. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Shadow Orb' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette deep purple and magenta with black core and pink rim light.
```

## Kutsal Işın (`holy_ray`) — Tek hedefli saldırı · Efsanevi

### HOLY_RAY-ICON `holy_ray_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a thick beam of golden holy light with feather-like sparkles and a ring flare at the source. Palette: warm gold and white with soft cyan halo. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### HOLY_RAY-CHARGE `holy_ray_charge_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: CHARGE effect of the skill 'Holy Ray' that gathers in the caster's raised hand (a thick beam of golden holy light with feather-like sparkles and a ring flare at the source). Palette: warm gold and white with soft cyan halo. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### HOLY_RAY-RELEASE `holy_ray_release_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: RELEASE / CAST burst of 'Holy Ray' at the moment it leaves the caster's hand. Palette: warm gold and white with soft cyan halo. Frame 1 bright flash point, frame 2 expanding shock ring, frame 3 energy burst with streaks, frame 4 particles flying outward, frame 5 fading ring, frame 6 drifting sparks, frame 7 faint glow, frame 8 almost gone. Light-based effect for additive blending, no character, no hand. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### HOLY_RAY-PROJECTILE `holy_ray_projectile_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: PROJECTILE loop of 'Holy Ray' (a thick beam of golden holy light with feather-like sparkles and a ring flare at the source) flying to the RIGHT: head on the right side of each cell, tail streaming to the LEFT. Palette: warm gold and white with soft cyan halo. The projectile stays at the exact same center point and scale in all 8 cells; only its internal animation changes (flicker, rotating details, trailing sparks, flame/crystal/energy shimmer). Seamless loop where frame 8 flows into frame 1. Light-based, additive blending friendly. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### HOLY_RAY-IMPACT `holy_ray_impact_vfx.png` (1024x512 veya 1024x768, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: IMPACT / HIT effect of 'Holy Ray' on an enemy (no enemy drawn). Palette: warm gold and white with soft cyan halo. Frame 1 first contact flash, frame 2 main explosion burst, frame 3 largest bloom with shock wave ring, frame 4 element particles flying out, frame 5 dissipating energy with smoke/residue, frame 6 fading ring, frame 7 faint sparks, frame 8 almost empty. Centered on the ground-hit point. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Holy Ray' at a monster on the right, the effect at maximum power: a thick beam of golden holy light with feather-like sparkles and a ring flare at the source, palette warm gold and white with soft cyan halo. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Holy Ray' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette warm gold and white with soft cyan halo.
```

## Meteor Yağmuru (`meteor_rain`) — Alan etkili saldırı (AOE) · Olağanüstü

### METEOR_RAIN-ICON `meteor_rain_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: four flaming rock meteors falling diagonally, each ending in a crater burst. Palette: molten orange-red meteors with smoky dark rocks and yellow cores. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### METEOR_RAIN-CHARGE `meteor_rain_charge_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: CHARGE effect of the skill 'Meteor Rain' that gathers in the caster's raised hand (four flaming rock meteors falling diagonally, each ending in a crater burst). Palette: molten orange-red meteors with smoky dark rocks and yellow cores. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### METEOR_RAIN-GROUND_WARNING `meteor_rain_ground_warning_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: GROUND WARNING magic circle for 'Meteor Rain' seen from a slight top-down oblique angle as a flat ellipse (width twice the height). Palette: molten orange-red meteors with smoky dark rocks and yellow cores. Frame 1 thin ring draws in, frame 2 runes appear, frame 3 inner pattern fills, frame 4 brighter glow, frames 5-8 gently pulsing rotating runes. Light-based, additive blending, loopable from frame 4 to frame 8. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### METEOR_RAIN-FALLING_OR_MAIN `meteor_rain_main_vfx.png`
**ÜRETME — mevcut dosya kullanılacak:** a/fx/cin_met.webp satır 1 (mevcut)

### METEOR_RAIN-IMPACT `meteor_rain_impact_vfx.png`
**ÜRETME — mevcut dosya kullanılacak:** a/fx/cin_met.webp satır 2 (mevcut)

### METEOR_RAIN-PERSISTENT `meteor_rain_area_loop_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: PERSISTENT AREA LOOP for 'Meteor Rain' (four flaming rock meteors falling diagonally, each ending in a crater burst): the remaining ground effect while damage ticks happen, oblique ground ellipse, centered. Palette: molten orange-red meteors with smoky dark rocks and yellow cores. Seamless 8-frame loop. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Meteor Rain' at a monster on the right, the effect at maximum power: four flaming rock meteors falling diagonally, each ending in a crater burst, palette molten orange-red meteors with smoky dark rocks and yellow cores. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Meteor Rain' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette molten orange-red meteors with smoky dark rocks and yellow cores.
```

## Buz Fırtınası (`blizzard`) — Alan etkili saldırı (AOE) · Nadir

### BLIZZARD-ICON `blizzard_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a swirling snowstorm vortex with flying ice shards over a frosty ground circle. Palette: cyan white snow with ice shards and pale blue swirl. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### BLIZZARD-CHARGE `blizzard_charge_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: CHARGE effect of the skill 'Blizzard' that gathers in the caster's raised hand (a swirling snowstorm vortex with flying ice shards over a frosty ground circle). Palette: cyan white snow with ice shards and pale blue swirl. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### BLIZZARD-GROUND_WARNING `blizzard_ground_warning_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: GROUND WARNING magic circle for 'Blizzard' seen from a slight top-down oblique angle as a flat ellipse (width twice the height). Palette: cyan white snow with ice shards and pale blue swirl. Frame 1 thin ring draws in, frame 2 runes appear, frame 3 inner pattern fills, frame 4 brighter glow, frames 5-8 gently pulsing rotating runes. Light-based, additive blending, loopable from frame 4 to frame 8. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### BLIZZARD-FALLING_OR_MAIN `blizzard_main_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: MAIN AREA EFFECT for 'Blizzard' (a swirling snowstorm vortex with flying ice shards over a frosty ground circle) as it is cast over the ground area, seen from a slight oblique angle, centered at the ground point. Palette: cyan white snow with ice shards and pale blue swirl. Frames 1-3 the effect builds up and expands, frames 4-8 full-strength loop (rotating/swirling/bubbling) that can repeat while damage ticks happen. Light-based where possible. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### BLIZZARD-IMPACT `blizzard_impact_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: IMPACT / HIT effect of 'Blizzard' on an enemy (no enemy drawn). Palette: cyan white snow with ice shards and pale blue swirl. Frame 1 first contact flash, frame 2 main explosion burst, frame 3 largest bloom with shock wave ring, frame 4 element particles flying out, frame 5 dissipating energy with smoke/residue, frame 6 fading ring, frame 7 faint sparks, frame 8 almost empty. Centered on the ground-hit point. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### BLIZZARD-PERSISTENT `blizzard_area_loop_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: PERSISTENT AREA LOOP for 'Blizzard' (a swirling snowstorm vortex with flying ice shards over a frosty ground circle): the remaining ground effect while damage ticks happen, oblique ground ellipse, centered. Palette: cyan white snow with ice shards and pale blue swirl. Seamless 8-frame loop. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Blizzard' at a monster on the right, the effect at maximum power: a swirling snowstorm vortex with flying ice shards over a frosty ground circle, palette cyan white snow with ice shards and pale blue swirl. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Blizzard' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette cyan white snow with ice shards and pale blue swirl.
```

## Zehir Bulutu (`toxic_cloud`) — Alan etkili saldırı (AOE) · Kaliteli

### TOXIC_CLOUD-ICON `toxic_cloud_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a bubbling poison gas cloud with skull-free bubbles and green drip splashes. Palette: acid green and purple bubbles with sickly yellow highlights. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### TOXIC_CLOUD-CHARGE `toxic_cloud_charge_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: CHARGE effect of the skill 'Toxic Cloud' that gathers in the caster's raised hand (a bubbling poison gas cloud with skull-free bubbles and green drip splashes). Palette: acid green and purple bubbles with sickly yellow highlights. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### TOXIC_CLOUD-GROUND_WARNING `toxic_cloud_ground_warning_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: GROUND WARNING magic circle for 'Toxic Cloud' seen from a slight top-down oblique angle as a flat ellipse (width twice the height). Palette: acid green and purple bubbles with sickly yellow highlights. Frame 1 thin ring draws in, frame 2 runes appear, frame 3 inner pattern fills, frame 4 brighter glow, frames 5-8 gently pulsing rotating runes. Light-based, additive blending, loopable from frame 4 to frame 8. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### TOXIC_CLOUD-FALLING_OR_MAIN `toxic_cloud_main_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: MAIN AREA EFFECT for 'Toxic Cloud' (a bubbling poison gas cloud with skull-free bubbles and green drip splashes) as it is cast over the ground area, seen from a slight oblique angle, centered at the ground point. Palette: acid green and purple bubbles with sickly yellow highlights. Frames 1-3 the effect builds up and expands, frames 4-8 full-strength loop (rotating/swirling/bubbling) that can repeat while damage ticks happen. Light-based where possible. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### TOXIC_CLOUD-IMPACT `toxic_cloud_impact_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: IMPACT / HIT effect of 'Toxic Cloud' on an enemy (no enemy drawn). Palette: acid green and purple bubbles with sickly yellow highlights. Frame 1 first contact flash, frame 2 main explosion burst, frame 3 largest bloom with shock wave ring, frame 4 element particles flying out, frame 5 dissipating energy with smoke/residue, frame 6 fading ring, frame 7 faint sparks, frame 8 almost empty. Centered on the ground-hit point. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### TOXIC_CLOUD-PERSISTENT `toxic_cloud_area_loop_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: PERSISTENT AREA LOOP for 'Toxic Cloud' (a bubbling poison gas cloud with skull-free bubbles and green drip splashes): the remaining ground effect while damage ticks happen, oblique ground ellipse, centered. Palette: acid green and purple bubbles with sickly yellow highlights. Seamless 8-frame loop. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Toxic Cloud' at a monster on the right, the effect at maximum power: a bubbling poison gas cloud with skull-free bubbles and green drip splashes, palette acid green and purple bubbles with sickly yellow highlights. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Toxic Cloud' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette acid green and purple bubbles with sickly yellow highlights.
```

## Karanlık Girdap (`void_vortex`) — Alan etkili saldırı (AOE) · Efsanevi

### VOID_VORTEX-ICON `void_vortex_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a swirling black hole vortex pulling in purple particles, ground ring of runes. Palette: violet and indigo spiral with magenta edge glow and black center. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### VOID_VORTEX-CHARGE `void_vortex_charge_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: CHARGE effect of the skill 'Void Vortex' that gathers in the caster's raised hand (a swirling black hole vortex pulling in purple particles, ground ring of runes). Palette: violet and indigo spiral with magenta edge glow and black center. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### VOID_VORTEX-GROUND_WARNING `void_vortex_ground_warning_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: GROUND WARNING magic circle for 'Void Vortex' seen from a slight top-down oblique angle as a flat ellipse (width twice the height). Palette: violet and indigo spiral with magenta edge glow and black center. Frame 1 thin ring draws in, frame 2 runes appear, frame 3 inner pattern fills, frame 4 brighter glow, frames 5-8 gently pulsing rotating runes. Light-based, additive blending, loopable from frame 4 to frame 8. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### VOID_VORTEX-FALLING_OR_MAIN `void_vortex_main_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: MAIN AREA EFFECT for 'Void Vortex' (a swirling black hole vortex pulling in purple particles, ground ring of runes) as it is cast over the ground area, seen from a slight oblique angle, centered at the ground point. Palette: violet and indigo spiral with magenta edge glow and black center. Frames 1-3 the effect builds up and expands, frames 4-8 full-strength loop (rotating/swirling/bubbling) that can repeat while damage ticks happen. Light-based where possible. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### VOID_VORTEX-IMPACT `void_vortex_impact_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: IMPACT / HIT effect of 'Void Vortex' on an enemy (no enemy drawn). Palette: violet and indigo spiral with magenta edge glow and black center. Frame 1 first contact flash, frame 2 main explosion burst, frame 3 largest bloom with shock wave ring, frame 4 element particles flying out, frame 5 dissipating energy with smoke/residue, frame 6 fading ring, frame 7 faint sparks, frame 8 almost empty. Centered on the ground-hit point. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### VOID_VORTEX-PERSISTENT `void_vortex_area_loop_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: PERSISTENT AREA LOOP for 'Void Vortex' (a swirling black hole vortex pulling in purple particles, ground ring of runes): the remaining ground effect while damage ticks happen, oblique ground ellipse, centered. Palette: violet and indigo spiral with magenta edge glow and black center. Seamless 8-frame loop. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Void Vortex' at a monster on the right, the effect at maximum power: a swirling black hole vortex pulling in purple particles, ground ring of runes, palette violet and indigo spiral with magenta edge glow and black center. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Void Vortex' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette violet and indigo spiral with magenta edge glow and black center.
```

## Öfke Modu (`berserk_mode`) — Self buff · Olağanüstü

### BERSERK_MODE-ICON `berserk_mode_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a fiery red rage aura rising around the hero with angry flame wisps. Palette: crimson red and orange with dark red smoke and white sparks. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### BERSERK_MODE-ACTIVATION `berserk_mode_activation_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: ACTIVATION burst of the self-skill 'Berserk Mode' around a standing character at the character's feet (no character drawn, leave the center empty): a fiery red rage aura rising around the hero with angry flame wisps. Palette: crimson red and orange with dark red smoke and white sparks. Frame 1 magic circle appears under the feet as a flat ellipse, frame 2 circle brightens with rising energy, frame 3 vertical energy column bursts upward, frame 4 big activation flash and shock ring, frame 5 particles rising, frame 6 energy settles, frame 7 glow fades, frame 8 almost gone. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### BERSERK_MODE-LOOP_BACK `berserk_mode_loop_back_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP BACK layer of 'Berserk Mode' that is drawn BEHIND the character: a fiery red rage aura rising around the hero with angry flame wisps. Palette: crimson red and orange with dark red smoke and white sparks. The center of each cell must stay mostly empty (a tall oval hole where the character will stand, about 40% of the cell width) so the character is never hidden. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### BERSERK_MODE-LOOP_FRONT `berserk_mode_loop_front_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP FRONT layer of 'Berserk Mode' drawn IN FRONT of the character: only a few light wisps, sparks and rim lights near the edges and bottom of the cell, center empty so the character stays fully visible. Palette: crimson red and orange with dark red smoke and white sparks. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### BERSERK_MODE-END `berserk_mode_end_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF END effect of 'Berserk Mode': the aura and energy particles disperse and vanish (a fiery red rage aura rising around the hero with angry flame wisps). Palette: crimson red and orange with dark red smoke and white sparks. Frame 1 aura flickers, frame 2 aura cracks, frame 3 aura breaks into particles, frames 4-7 particles float up and fade, frame 8 empty-ish. Center stays empty for the character. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Berserk Mode' at a monster on the right, the effect at maximum power: a fiery red rage aura rising around the hero with angry flame wisps, palette crimson red and orange with dark red smoke and white sparks. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Berserk Mode' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette crimson red and orange with dark red smoke and white sparks.
```

## Kritik Odak (`crit_focus`) — Self buff · Nadir

### CRIT_FOCUS-ICON `crit_focus_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a sharp focused crosshair ring with golden light streaks around the hero. Palette: bright gold and white with thin cyan lines. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### CRIT_FOCUS-ACTIVATION `crit_focus_activation_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: ACTIVATION burst of the self-skill 'Crit Focus' around a standing character at the character's feet (no character drawn, leave the center empty): a sharp focused crosshair ring with golden light streaks around the hero. Palette: bright gold and white with thin cyan lines. Frame 1 magic circle appears under the feet as a flat ellipse, frame 2 circle brightens with rising energy, frame 3 vertical energy column bursts upward, frame 4 big activation flash and shock ring, frame 5 particles rising, frame 6 energy settles, frame 7 glow fades, frame 8 almost gone. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### CRIT_FOCUS-LOOP_BACK `crit_focus_loop_back_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP BACK layer of 'Crit Focus' that is drawn BEHIND the character: a sharp focused crosshair ring with golden light streaks around the hero. Palette: bright gold and white with thin cyan lines. The center of each cell must stay mostly empty (a tall oval hole where the character will stand, about 40% of the cell width) so the character is never hidden. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### CRIT_FOCUS-LOOP_FRONT `crit_focus_loop_front_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP FRONT layer of 'Crit Focus' drawn IN FRONT of the character: only a few light wisps, sparks and rim lights near the edges and bottom of the cell, center empty so the character stays fully visible. Palette: bright gold and white with thin cyan lines. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### CRIT_FOCUS-END `crit_focus_end_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF END effect of 'Crit Focus': the aura and energy particles disperse and vanish (a sharp focused crosshair ring with golden light streaks around the hero). Palette: bright gold and white with thin cyan lines. Frame 1 aura flickers, frame 2 aura cracks, frame 3 aura breaks into particles, frames 4-7 particles float up and fade, frame 8 empty-ish. Center stays empty for the character. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Crit Focus' at a monster on the right, the effect at maximum power: a sharp focused crosshair ring with golden light streaks around the hero, palette bright gold and white with thin cyan lines. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Crit Focus' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette bright gold and white with thin cyan lines.
```

## Büyülü Kalkan (`mana_shield`) — Savunma / iyileştirme · Kaliteli

### MANA_SHIELD-ICON `mana_shield_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a translucent hexagon-patterned magic bubble shield around the hero. Palette: royal blue and cyan with white hex-pattern highlights. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### MANA_SHIELD-ACTIVATION `mana_shield_activation_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: ACTIVATION burst of the self-skill 'Arcane Shield' around a standing character at the character's feet (no character drawn, leave the center empty): a translucent hexagon-patterned magic bubble shield around the hero. Palette: royal blue and cyan with white hex-pattern highlights. Frame 1 magic circle appears under the feet as a flat ellipse, frame 2 circle brightens with rising energy, frame 3 vertical energy column bursts upward, frame 4 big activation flash and shock ring, frame 5 particles rising, frame 6 energy settles, frame 7 glow fades, frame 8 almost gone. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### MANA_SHIELD-LOOP_BACK `mana_shield_loop_back_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP BACK layer of 'Arcane Shield' that is drawn BEHIND the character: a translucent hexagon-patterned magic bubble shield around the hero. Palette: royal blue and cyan with white hex-pattern highlights. The center of each cell must stay mostly empty (a tall oval hole where the character will stand, about 40% of the cell width) so the character is never hidden. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### MANA_SHIELD-LOOP_FRONT `mana_shield_loop_front_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP FRONT layer of 'Arcane Shield' drawn IN FRONT of the character: only a few light wisps, sparks and rim lights near the edges and bottom of the cell, center empty so the character stays fully visible. Palette: royal blue and cyan with white hex-pattern highlights. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### MANA_SHIELD-END `mana_shield_end_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF END effect of 'Arcane Shield': the aura and energy particles disperse and vanish (a translucent hexagon-patterned magic bubble shield around the hero). Palette: royal blue and cyan with white hex-pattern highlights. Frame 1 aura flickers, frame 2 aura cracks, frame 3 aura breaks into particles, frames 4-7 particles float up and fade, frame 8 empty-ish. Center stays empty for the character. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Arcane Shield' at a monster on the right, the effect at maximum power: a translucent hexagon-patterned magic bubble shield around the hero, palette royal blue and cyan with white hex-pattern highlights. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Arcane Shield' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette royal blue and cyan with white hex-pattern highlights.
```

## Şifa Işığı (`heal_light`) — Savunma / iyileştirme · Üstün

### HEAL_LIGHT-ICON `heal_light_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: warm green-gold light pillar with floating plus-shaped sparkles and leaves. Palette: soft green and gold with white sparkles. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### HEAL_LIGHT-ACTIVATION `heal_light_activation_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: ACTIVATION burst of the self-skill 'Healing Light' around a standing character at the character's feet (no character drawn, leave the center empty): warm green-gold light pillar with floating plus-shaped sparkles and leaves. Palette: soft green and gold with white sparkles. Frame 1 magic circle appears under the feet as a flat ellipse, frame 2 circle brightens with rising energy, frame 3 vertical energy column bursts upward, frame 4 big activation flash and shock ring, frame 5 particles rising, frame 6 energy settles, frame 7 glow fades, frame 8 almost gone. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### HEAL_LIGHT-LOOP_BACK `heal_light_loop_back_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP BACK layer of 'Healing Light' that is drawn BEHIND the character: warm green-gold light pillar with floating plus-shaped sparkles and leaves. Palette: soft green and gold with white sparkles. The center of each cell must stay mostly empty (a tall oval hole where the character will stand, about 40% of the cell width) so the character is never hidden. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### HEAL_LIGHT-LOOP_FRONT `heal_light_loop_front_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP FRONT layer of 'Healing Light' drawn IN FRONT of the character: only a few light wisps, sparks and rim lights near the edges and bottom of the cell, center empty so the character stays fully visible. Palette: soft green and gold with white sparkles. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### HEAL_LIGHT-END `heal_light_end_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF END effect of 'Healing Light': the aura and energy particles disperse and vanish (warm green-gold light pillar with floating plus-shaped sparkles and leaves). Palette: soft green and gold with white sparkles. Frame 1 aura flickers, frame 2 aura cracks, frame 3 aura breaks into particles, frames 4-7 particles float up and fade, frame 8 empty-ish. Center stays empty for the character. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Healing Light' at a monster on the right, the effect at maximum power: warm green-gold light pillar with floating plus-shaped sparkles and leaves, palette soft green and gold with white sparkles. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Healing Light' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette soft green and gold with white sparkles.
```

## Yenilenme Çiçeği (`regen_bloom`) — Savunma / iyileştirme · Nadir

### REGEN_BLOOM-ICON `regen_bloom_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a glowing flower blooming at the hero's feet releasing healing petals. Palette: fresh green and pink petals with golden pollen. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### REGEN_BLOOM-ACTIVATION `regen_bloom_activation_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: ACTIVATION burst of the self-skill 'Regen Bloom' around a standing character at the character's feet (no character drawn, leave the center empty): a glowing flower blooming at the hero's feet releasing healing petals. Palette: fresh green and pink petals with golden pollen. Frame 1 magic circle appears under the feet as a flat ellipse, frame 2 circle brightens with rising energy, frame 3 vertical energy column bursts upward, frame 4 big activation flash and shock ring, frame 5 particles rising, frame 6 energy settles, frame 7 glow fades, frame 8 almost gone. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### REGEN_BLOOM-LOOP_BACK `regen_bloom_loop_back_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP BACK layer of 'Regen Bloom' that is drawn BEHIND the character: a glowing flower blooming at the hero's feet releasing healing petals. Palette: fresh green and pink petals with golden pollen. The center of each cell must stay mostly empty (a tall oval hole where the character will stand, about 40% of the cell width) so the character is never hidden. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### REGEN_BLOOM-LOOP_FRONT `regen_bloom_loop_front_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP FRONT layer of 'Regen Bloom' drawn IN FRONT of the character: only a few light wisps, sparks and rim lights near the edges and bottom of the cell, center empty so the character stays fully visible. Palette: fresh green and pink petals with golden pollen. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### REGEN_BLOOM-END `regen_bloom_end_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF END effect of 'Regen Bloom': the aura and energy particles disperse and vanish (a glowing flower blooming at the hero's feet releasing healing petals). Palette: fresh green and pink petals with golden pollen. Frame 1 aura flickers, frame 2 aura cracks, frame 3 aura breaks into particles, frames 4-7 particles float up and fade, frame 8 empty-ish. Center stays empty for the character. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Regen Bloom' at a monster on the right, the effect at maximum power: a glowing flower blooming at the hero's feet releasing healing petals, palette fresh green and pink petals with golden pollen. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Regen Bloom' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette fresh green and pink petals with golden pollen.
```

## İlahi Siper (`divine_aegis`) — Savunma / iyileştirme · Ölümsüz

### DIVINE_AEGIS-ICON `divine_aegis_icon.png` (1024x1024 beyaz arka plan)
```
Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: a golden angelic shield with feather wings and halo ring. Palette: radiant gold, white and rose-gold with feather wings. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements.
```

### DIVINE_AEGIS-ACTIVATION `divine_aegis_activation_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: ACTIVATION burst of the self-skill 'Divine Aegis' around a standing character at the character's feet (no character drawn, leave the center empty): a golden angelic shield with feather wings and halo ring. Palette: radiant gold, white and rose-gold with feather wings. Frame 1 magic circle appears under the feet as a flat ellipse, frame 2 circle brightens with rising energy, frame 3 vertical energy column bursts upward, frame 4 big activation flash and shock ring, frame 5 particles rising, frame 6 energy settles, frame 7 glow fades, frame 8 almost gone. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### DIVINE_AEGIS-LOOP_BACK `divine_aegis_loop_back_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP BACK layer of 'Divine Aegis' that is drawn BEHIND the character: a golden angelic shield with feather wings and halo ring. Palette: radiant gold, white and rose-gold with feather wings. The center of each cell must stay mostly empty (a tall oval hole where the character will stand, about 40% of the cell width) so the character is never hidden. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### DIVINE_AEGIS-LOOP_FRONT `divine_aegis_loop_front_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF LOOP FRONT layer of 'Divine Aegis' drawn IN FRONT of the character: only a few light wisps, sparks and rim lights near the edges and bottom of the cell, center empty so the character stays fully visible. Palette: radiant gold, white and rose-gold with feather wings. Seamless 8-frame loop. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

### DIVINE_AEGIS-END `divine_aegis_end_vfx.png` (1024x512, 4x2, siyah)
```
Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off. Subject: BUFF END effect of 'Divine Aegis': the aura and energy particles disperse and vanish (a golden angelic shield with feather wings and halo ring). Palette: radiant gold, white and rose-gold with feather wings. Frame 1 aura flickers, frame 2 aura cracks, frame 3 aura breaks into particles, frames 4-7 particles float up and fade, frame 8 empty-ish. Center stays empty for the character. Light-based, additive. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX.
```

**Ön izleme (görsel onay, oyunda kullanılmaz):**
```
Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting 'Divine Aegis' at a monster on the right, the effect at maximum power: a golden angelic shield with feather wings and halo ring, palette radiant gold, white and rose-gold with feather wings. Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX. No UI, no text.
```
```
Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of 'Divine Aegis' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette radiant gold, white and rose-gold with feather wings.
```
