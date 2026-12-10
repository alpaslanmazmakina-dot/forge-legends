import json,os
OUT='/home/claude/forge-legends/docs/skills'
os.makedirs(OUT,exist_ok=True)
RN=['Normal','Üstün','Kaliteli','Nadir','Olağanüstü','Efsanevi','Ölümsüz']
PPS=[.37,.45,.6,.65,.85,1.05,1.2]   # mevcut SKS tablosundan çıkarılan saniye başı hasar katsayısı (r'ye göre)

# ---- MEVCUT 19 YETENEK (görseller KORUNUR: a/i/bk_*.webp) ----
EXIST=[('sprout','Filiz Atışı','A',0),('bomb','Mantı Bombası','B',0),('combo','Mantı Kombosu','A',0),('thorn','Diken Topluluğu','E',1),('leaf','Yaprak Fırtınası','B',1),('claw','Kızıl Pençe','A',2),('haste','Hızlı Güçlendirici','C',2),('pearl','Deniz Boncuğu','E',3),('icef','Buz Çiçeği','E',3),('bat','Yarasa İzi','B',4),('pflame','Mor Alev','A',4),('fog','Baş Döndürücü Büyü','E',5),('ghost','Belirsiz Kader','A',5),('storm','Fırtına Geçişi','C',5),('flash','Şimşek Baskını','D',6),('lock','Yüz Darbe Bin Kilit','D',6),('moon','Kanlı Ay Düşüşü','B',6),('web','Evrensel Ağ','C',6),('crown',"Atalar'ın İlahi İradesi",'C',6)]

# ---- YENİ 15 GENEL YETENEK ----
# id,tr,en,r,cat,elem,cd,cast_ms,targets,hits,extra,palette/visual
NEW=[
 dict(id='fireball',tr='Ateş Topu',en='Fireball',r=1,cat='A',el='fire',cd=10,cast=500,tg=1,hits=1,aoe=0,pal='orange-red fire ball with a white-yellow core and a faint blue-purple edge flame',look='a fat round comet-like fireball, flame tail streaming behind, embers',eff='Yanma: 3 sn, saniyede %12 hasar'),
 dict(id='ice_lance',tr='Buz Mızrağı',en='Ice Lance',r=2,cat='A',el='ice',cd=11,cast=450,tg=1,hits=1,aoe=0,pal='icy cyan and white with deep blue edges and frost sparkles',look='a long crystalline ice spear with spiral frost trail',eff='Yavaşlatma %30, 2 sn'),
 dict(id='thunder_strike',tr='Yıldırım Darbesi',en='Thunder Strike',r=3,cat='A',el='bolt',cd=14,cast=600,tg=1,hits=1,aoe=0,pal='electric yellow and white with violet arcs',look='a thick jagged lightning bolt falling from the sky onto one target',eff='Sersemletme 1 sn'),
 dict(id='shadow_orb',tr='Karanlık Enerji Küresi',en='Shadow Orb',r=4,cat='A',el='dark',cd=13,cast=550,tg=1,hits=2,aoe=0,pal='deep purple and magenta with black core and pink rim light',look='a swirling dark energy sphere with orbiting wisps and tiny skull-less spirit sparks',eff='Savunma azaltma %15, 4 sn'),
 dict(id='holy_ray',tr='Kutsal Işın',en='Holy Ray',r=5,cat='A',el='holy',cd=17,cast=700,tg=1,hits=3,aoe=0,pal='warm gold and white with soft cyan halo',look='a thick beam of golden holy light with feather-like sparkles and a ring flare at the source',eff='Boss üzerinde +%15 hasar (Kutsal damga)'),
 dict(id='meteor_rain',tr='Meteor Yağmuru',en='Meteor Rain',r=4,cat='B',el='fire',cd=18,cast=700,tg=5,hits=4,aoe=1,pal='molten orange-red meteors with smoky dark rocks and yellow cores',look='four flaming rock meteors falling diagonally, each ending in a crater burst',eff='Yanma 3 sn'),
 dict(id='blizzard',tr='Buz Fırtınası',en='Blizzard',r=3,cat='B',el='ice',cd=16,cast=650,tg=5,hits=5,aoe=1,pal='cyan white snow with ice shards and pale blue swirl',look='a swirling snowstorm vortex with flying ice shards over a frosty ground circle',eff='Yavaşlatma %35, 3 sn'),
 dict(id='toxic_cloud',tr='Zehir Bulutu',en='Toxic Cloud',r=2,cat='B',el='poison',cd=15,cast=600,tg=5,hits=6,aoe=1,pal='acid green and purple bubbles with sickly yellow highlights',look='a bubbling poison gas cloud with skull-free bubbles and green drip splashes',eff='Zehir: 5 sn, saniyede %10'),
 dict(id='void_vortex',tr='Karanlık Girdap',en='Void Vortex',r=5,cat='B',el='dark',cd=22,cast=800,tg=5,hits=6,aoe=1,pal='violet and indigo spiral with magenta edge glow and black center',look='a swirling black hole vortex pulling in purple particles, ground ring of runes',eff='Düşmanları merkeze çeker, sersemletme 0.5 sn'),
 dict(id='berserk_mode',tr='Öfke Modu',en='Berserk Mode',r=4,cat='C',el='blood',cd=24,cast=450,tg=0,hits=0,aoe=0,pal='crimson red and orange with dark red smoke and white sparks',look='a fiery red rage aura rising around the hero with angry flame wisps',eff='Saldırı gücü +%35, saldırı hızı +%20, 8 sn'),
 dict(id='crit_focus',tr='Kritik Odak',en='Crit Focus',r=3,cat='C',el='bolt',cd=20,cast=400,tg=0,hits=0,aoe=0,pal='bright gold and white with thin cyan lines',look='a sharp focused crosshair ring with golden light streaks around the hero',eff='Kritik şansı +%20, kritik hasarı +%30, 8 sn'),
 dict(id='mana_shield',tr='Büyülü Kalkan',en='Arcane Shield',r=2,cat='D',el='arcane',cd=22,cast=450,tg=0,hits=0,aoe=0,pal='royal blue and cyan with white hex-pattern highlights',look='a translucent hexagon-patterned magic bubble shield around the hero',eff='Maksimum canın %25\'i kadar kalkan, 6 sn'),
 dict(id='heal_light',tr='Şifa Işığı',en='Healing Light',r=1,cat='D',el='holy',cd=18,cast=500,tg=0,hits=0,aoe=0,pal='soft green and gold with white sparkles',look='warm green-gold light pillar with floating plus-shaped sparkles and leaves',eff='Anında maksimum canın %20\'sini yeniler'),
 dict(id='regen_bloom',tr='Yenilenme Çiçeği',en='Regen Bloom',r=3,cat='D',el='nature',cd=26,cast=500,tg=0,hits=0,aoe=0,pal='fresh green and pink petals with golden pollen',look='a glowing flower blooming at the hero\'s feet releasing healing petals',eff='8 sn boyunca saniyede maks. canın %4\'ü'),
 dict(id='divine_aegis',tr='İlahi Siper',en='Divine Aegis',r=6,cat='D',el='holy',cd=40,cast=600,tg=0,hits=0,aoe=0,pal='radiant gold, white and rose-gold with feather wings',look='a golden angelic shield with feather wings and halo ring',eff='3 sn dokunulmazlık, ardından 5 sn %30 hasar azaltma'),
]
CATN={'A':'Tek hedefli saldırı','B':'Alan etkili saldırı (AOE)','C':'Self buff','D':'Savunma / iyileştirme','E':'Kontrol / zayıflatma'}
for s in NEW:
    base=PPS[s['r']]*s['cd']
    if s['cat']=='A': s['m']=round(base,1)
    elif s['cat']=='B': s['m']=round(base*.8,1)   # hedef başına, en çok 5 hedef
    else: s['m']=0
    s['lv']=dict(max=30,per_level='+%12 (mevcut BKM formülü)',copies_merge='mevcut kopya birleştirme sistemi')
    s['rarity']=RN[s['r']]
STATUS=[('freeze','Donma','ice cyan frost shell with icicles forming on the body outline'),('poison','Zehirlenme','green toxic bubbles rising with dripping poison drops'),('burn','Yanma','small orange flames licking upward with embers'),('stun','Sersemletme','golden stars and small lightning circling above the head'),('slow','Yavaşlama','blue-purple heavy chains of time ripples and a slow clock swirl'),('defbreak','Savunma Kırılması','cracking orange-white shield shards breaking apart')]

# ---------- JSON ----------
db=dict(version=1,notes='Mevcut SKS (19) korunur, 15 yeni genel yetenek eklenir. Hasar: m = rarity_pps*cd (A) / *0.8 hedef başı (B). Sınıf yeteneği Kan İmparatorluğu AYRI kalır.',
 rarity=RN,rarity_pps=PPS,categories=CATN,
 existing=[dict(id=i,tr=n,cat=c,r=r,icon=f'a/i/bk_{i}.webp',note='görseller korunur') for i,n,c,r in EXIST],
 new=NEW,status=[dict(id=i,tr=n) for i,n,_ in STATUS])
json.dump(db,open(f'{OUT}/SKILL_DATABASE.json','w'),ensure_ascii=False,indent=1)

# ---------- ASSET LISTS ----------
def assets(s):
    c=s['cat'];i=s['id'];L=[('icon','1024x1024 beyaz arka plan',f'{i}_icon.png')]
    if c=='A': L+= [('charge','1024x512, 4x2, siyah',f'{i}_charge_vfx.png'),('release','1024x512, 4x2, siyah',f'{i}_release_vfx.png'),('projectile','1024x512, 4x2, siyah',f'{i}_projectile_vfx.png'),('impact','1024x512 veya 1024x768, siyah',f'{i}_impact_vfx.png')]
    if c=='B': L+= [('charge','1024x512, 4x2, siyah',f'{i}_charge_vfx.png'),('ground_warning','1024x512, 4x2, siyah',f'{i}_ground_warning_vfx.png'),('falling_or_main','1024x512, 4x2, siyah',f'{i}_main_vfx.png'),('impact','1024x512, 4x2, siyah',f'{i}_impact_vfx.png'),('persistent','1024x512, 4x2, siyah',f'{i}_area_loop_vfx.png')]
    if c in 'CD': L+= [('activation','1024x512, 4x2, siyah',f'{i}_activation_vfx.png'),('loop_back','1024x512, 4x2, siyah',f'{i}_loop_back_vfx.png'),('loop_front','1024x512, 4x2, siyah',f'{i}_loop_front_vfx.png'),('end','1024x512, 4x2, siyah',f'{i}_end_vfx.png')]
    return L
REUSE={('fireball','projectile'):'a/fx/cin_fb.webp satır 1 (mevcut) — yeniden üretme',('fireball','impact'):'a/fx/cin_fb.webp satır 2 (mevcut) — yeniden üretme',('meteor_rain','falling_or_main'):'a/fx/cin_met.webp satır 1 (mevcut)',('meteor_rain','impact'):'a/fx/cin_met.webp satır 2 (mevcut)'}
tot=0;rows=[]
for s in NEW:
    for a,sz,fn in assets(s):
        tot+=1;rows.append((s['id'],a,sz,fn))
tot_new=len(rows)-len(REUSE)
shared=3+len(STATUS)
open('/tmp/skstat.json','w').write(json.dumps(dict(skills=len(NEW)+len(EXIST),new=len(NEW),new_images=tot_new,shared=shared,reuse=len(REUSE))))

# ---------- PROMPT ŞABLONLARI ----------
STYLE='Premium Korean mobile idle RPG VFX, cute stylized chibi fantasy, clean 2D game art, vibrant saturated colors, smooth gradients, bright glowing core, layered particles, strong readable silhouette, cartoon fantasy VFX'
SHEET='Create a sprite sheet image, landscape 2:1 (target 1024x512 px), a perfectly regular grid of 4 columns x 2 rows = 8 equal cells of 256x256 px, frames read left-to-right then top-to-bottom. Pure solid black background #000000 in every cell. No text, no numbers, no grid lines, no borders, no labels. Every cell has the effect centered on the same center point, same scale, nothing touches or crosses the cell edges, nothing cut off.'
def p_icon(s):
    return f"Create an image: a single skill icon for a mobile RPG skill bar, 1024x1024 square, pure white background, ONE object only: {s['look']}. Palette: {s['pal']}. {STYLE}. Thick clean dark outline, bold readable shape that is still clear when shrunk to 64 px, centered with margin, soft inner glow. No text, no numbers, no level, no frame, no rarity border, no background elements."
def p_charge(s):
    return f"{SHEET} Subject: CHARGE effect of the skill '{s['en']}' that gathers in the caster's raised hand ({s['look']}). Palette: {s['pal']}. Progression: frame 1 tiny spark, frame 2 small swirling particles, frame 3 growing orb of energy, frame 4 bright rotating core, frame 5 bigger with orbiting sparks, frame 6 nearly full energy with rim flare, frame 7 maximum charge intense glow, frame 8 peak compressed flash right before release. Light-based effect for additive blending, no character, no hand, no body. {STYLE}."
def p_release(s):
    return f"{SHEET} Subject: RELEASE / CAST burst of '{s['en']}' at the moment it leaves the caster's hand. Palette: {s['pal']}. Frame 1 bright flash point, frame 2 expanding shock ring, frame 3 energy burst with streaks, frame 4 particles flying outward, frame 5 fading ring, frame 6 drifting sparks, frame 7 faint glow, frame 8 almost gone. Light-based effect for additive blending, no character, no hand. {STYLE}."
def p_proj(s):
    return f"{SHEET} Subject: PROJECTILE loop of '{s['en']}' ({s['look']}) flying to the RIGHT: head on the right side of each cell, tail streaming to the LEFT. Palette: {s['pal']}. The projectile stays at the exact same center point and scale in all 8 cells; only its internal animation changes (flicker, rotating details, trailing sparks, flame/crystal/energy shimmer). Seamless loop where frame 8 flows into frame 1. Light-based, additive blending friendly. {STYLE}."
def p_impact(s):
    return f"{SHEET} Subject: IMPACT / HIT effect of '{s['en']}' on an enemy (no enemy drawn). Palette: {s['pal']}. Frame 1 first contact flash, frame 2 main explosion burst, frame 3 largest bloom with shock wave ring, frame 4 element particles flying out, frame 5 dissipating energy with smoke/residue, frame 6 fading ring, frame 7 faint sparks, frame 8 almost empty. Centered on the ground-hit point. {STYLE}."
def p_gw(s):
    return f"{SHEET} Subject: GROUND WARNING magic circle for '{s['en']}' seen from a slight top-down oblique angle as a flat ellipse (width twice the height). Palette: {s['pal']}. Frame 1 thin ring draws in, frame 2 runes appear, frame 3 inner pattern fills, frame 4 brighter glow, frames 5-8 gently pulsing rotating runes. Light-based, additive blending, loopable from frame 4 to frame 8. {STYLE}."
def p_main(s):
    if s['id']=='meteor_rain':
        return f"{SHEET} Subject: ONE FALLING METEOR for 'Meteor Rain': a flaming rock meteor falling diagonally from the upper-right to the lower-left, head at lower-left, long fire trail to the upper-right, centered. Palette: {s['pal']}. 8 flicker frames of the same pose and position, loopable. Rock and smoke parts are semi-opaque (alpha blending), flame parts are glowing (additive). {STYLE}."
    return f"{SHEET} Subject: MAIN AREA EFFECT for '{s['en']}' ({s['look']}) as it is cast over the ground area, seen from a slight oblique angle, centered at the ground point. Palette: {s['pal']}. Frames 1-3 the effect builds up and expands, frames 4-8 full-strength loop (rotating/swirling/bubbling) that can repeat while damage ticks happen. Light-based where possible. {STYLE}."
def p_loop(s):
    return f"{SHEET} Subject: PERSISTENT AREA LOOP for '{s['en']}' ({s['look']}): the remaining ground effect while damage ticks happen, oblique ground ellipse, centered. Palette: {s['pal']}. Seamless 8-frame loop. {STYLE}."
def p_act(s):
    return f"{SHEET} Subject: ACTIVATION burst of the self-skill '{s['en']}' around a standing character at the character's feet (no character drawn, leave the center empty): {s['look']}. Palette: {s['pal']}. Frame 1 magic circle appears under the feet as a flat ellipse, frame 2 circle brightens with rising energy, frame 3 vertical energy column bursts upward, frame 4 big activation flash and shock ring, frame 5 particles rising, frame 6 energy settles, frame 7 glow fades, frame 8 almost gone. Light-based, additive. {STYLE}."
def p_lb(s):
    return f"{SHEET} Subject: BUFF LOOP BACK layer of '{s['en']}' that is drawn BEHIND the character: {s['look']}. Palette: {s['pal']}. The center of each cell must stay mostly empty (a tall oval hole where the character will stand, about 40% of the cell width) so the character is never hidden. Seamless 8-frame loop. Light-based, additive. {STYLE}."
def p_lf(s):
    return f"{SHEET} Subject: BUFF LOOP FRONT layer of '{s['en']}' drawn IN FRONT of the character: only a few light wisps, sparks and rim lights near the edges and bottom of the cell, center empty so the character stays fully visible. Palette: {s['pal']}. Seamless 8-frame loop. Light-based, additive. {STYLE}."
def p_end(s):
    return f"{SHEET} Subject: BUFF END effect of '{s['en']}': the aura and energy particles disperse and vanish ({s['look']}). Palette: {s['pal']}. Frame 1 aura flickers, frame 2 aura cracks, frame 3 aura breaks into particles, frames 4-7 particles float up and fade, frame 8 empty-ish. Center stays empty for the character. Light-based, additive. {STYLE}."
PF=dict(icon=p_icon,charge=p_charge,release=p_release,projectile=p_proj,impact=p_impact,ground_warning=p_gw,falling_or_main=p_main,persistent=p_loop,activation=p_act,loop_back=p_lb,loop_front=p_lf,end=p_end)

md=['# SKILL_IMAGE_PROMPTS.md','','Her prompt bağımsızdır; doğrudan ChatGPT\'ye yapıştırılabilir. Efektler **siyah #000000** (additive), karakter animasyonu **magenta #FF00FF**. ChatGPT piksel ölçüsünü tam vermezse: görseli 2:1 kırp, 1024x512\'ye ölçekle, 256x256 hücrelere böl, her hücrenin içeriğini kendi merkezine hizala (oyunda yapılacak işlem: alpha = clip((max(r,g,b)-18)/90), renk un-premultiply).','','## Üretim sırası (yetenek başına)','1. Ikon → 2. Charge → 3. Release → 4. Projectile / Area → 5. Impact → 6. (aktivasyon/loop/end buff\'larda)','']
md+=['## Ortak: Vampir Lordu cast animasyonları (3 görsel)','',
'**Gerekli referans:** vampir karakterin mevcut sprite sheet görseli ChatGPT\'ye referans olarak eklenmeli (yüzü, saçı, pelerini DEĞİŞMEYECEK).','',
'### SHARED-CAST-1 `cast_single.png` (tek el fırlatma, 6 kare)','```',"Using the attached reference sprite of the vampire lord character (do NOT redesign: same face, white hair, red cape, outfit, accessories and body proportions), create a sprite sheet of a CAST animation: 6 frames in 3 columns x 2 rows, each cell exactly 277x277 px (total 831x554), pure magenta #FF00FF background, character facing RIGHT, same scale and same ground line in every frame. Frame 1 idle ready, frame 2 right hand raises, frame 3 hand fully raised palm open with body leaning back, frame 4 strong thrust forward with open palm, frame 5 follow-through arm extended, frame 6 recovering to idle. No magic effects, no energy balls, no glow drawn: only the character. No text, no grid lines.","```",'',
'Efekt çıkış noktası (spawn): karakter hücresinde x=%78, y=%42 (açık avuç).','',
'### SHARED-CAST-2 `cast_raise.png` (iki el yukarı, buff/heal, 8 kare)','```',"Using the attached reference sprite of the vampire lord character (do NOT redesign anything), create a sprite sheet of a BUFF/PRAYER animation: 8 frames in 4 columns x 2 rows, each cell exactly 277x277 px (total 1108x554), pure magenta #FF00FF background, facing RIGHT, same scale and ground line. Frames: 1 idle, 2 knees bend slightly, 3 both arms start rising, 4 arms raised above head, 5 arms fully up with chest forward, 6 hold pose, 7 arms come down, 8 back to idle. No effects drawn, only the character. No text, no grid lines.","```",'',
'Efekt noktası: karakterin ayakları (x=%50,y=%92) ve gövde merkezi (x=%50,y=%55).','',
'### SHARED-CAST-3 `cast_slam.png` (yere vurma, AOE, 6 kare)','```',"Using the attached reference sprite of the vampire lord character (do NOT redesign anything), create a sprite sheet of a GROUND-SLAM CAST animation: 6 frames in 3 columns x 2 rows, each cell exactly 277x277 px (total 831x554), pure magenta #FF00FF background, facing RIGHT, same scale and ground line. Frames: 1 idle, 2 crouch with one hand drawn back, 3 jump slightly with both arms up, 4 landing with fist/hand hitting the ground, 5 hold crouched, 6 stand up to idle. No effects drawn, only the character. No text, no grid lines.","```",'']
md+=['## Ortak: Durum (debuff) efektleri — düşman üstünde (6 görsel)','']
for i,n,d in STATUS:
    md+=[f'### STATUS-{i.upper()} `status_{i}_vfx.png` — {n}','```',f"{SHEET} Subject: STATUS effect '{n}' shown on top of an enemy (no enemy drawn, leave the center mostly empty as a tall oval): {d}. Frames 1-2 start (effect appears), frames 3-6 seamless loop, frames 7-8 end (effect vanishes). Vivid saturated colors, light-based, additive blending. {STYLE}.","```",'']
for s in NEW:
    md+=[f"## {s['tr']} (`{s['id']}`) — {CATN[s['cat']]} · {s['rarity']}",'']
    for a,sz,fn in assets(s):
        key=(s['id'],a)
        if key in REUSE:
            md+=[f'### {s["id"].upper()}-{a.upper()} `{fn}`','**ÜRETME — mevcut dosya kullanılacak:** '+REUSE[key],'']; continue
        md+=[f'### {s["id"].upper()}-{a.upper()} `{fn}` ({sz})','```',PF[a](s),'```','']
    md+=['**Ön izleme (görsel onay, oyunda kullanılmaz):**','```',f"Create an image: in-game screenshot style scene of a cute chibi vampire lord hero (white hair, red cape) standing on the left of a grassy night battlefield casting '{s['en']}' at a monster on the right, the effect at maximum power: {s['look']}, palette {s['pal']}. {STYLE}. No UI, no text.",'```','```',f"Create a 4x2 storyboard sheet (landscape 2:1, black separators not allowed, no text) of the full use of '{s['en']}' by a chibi vampire lord hero against a monster: 1 preparation, 2 energy gathering, 3 release, 4 projectile/area travel, 5 impact, 6 enemy reaction, 7 effect dissipating, 8 return to idle. Palette {s['pal']}.",'```','']
open(f'{OUT}/SKILL_IMAGE_PROMPTS.md','w').write('\n'.join(md))

# ---------- MASTER PLAN ----------
cnt={k:0 for k in CATN}
for _,_,c,_ in EXIST: cnt[c]+=1
for s in NEW: cnt[s['cat']]+=1
mp=['# SKILL_MASTER_PLAN.md','',
'## 1. Mevcut sistemin analizi (kod: kivilcim/index.html)',
'- Genel yetenek kataloğu `SKS` (19 yetenek, `c:\'all\'`), nadirlik 0-6: '+', '.join(RN)+'. Renkler `SKC`, hasar çarpanı `SKOW`.',
'- Hasar formülü `BKM(b,l)=b*(1+0.12*(lv-1))`; seviye üst sınırı `SKMAX=30`; kopya birleştirme `S.skills[k].copies`.',
'- Slotlar: 3 set, set başına en çok 5 yetenek; OTO düğmesi `S.autoSk`; beklemeler `cd` alanı (6-30 sn).',
'- **Vampir Lordu (NAR) modunda genel yetenekler şu an kapalı:** `NOSK=true` ("yetenekler geçici kapalı"). Tek aktif sınıf yeteneği **Kan İmparatorluğu** (`giant`). Bu plan genel yetenekleri geri açar; Kan İmparatorluğu ve diğer sınıf yetenekleri (`CACT`, `NSKL`) AYRI kalır.',
'- 17 yeteneğin ikonu `a/i/bk_*.webp` (160x160) olarak mevcut; `sprout` ve `haste` emoji kullanıyor. Efektler eski atlas `a/fx/*` (`FXM` tablosu) ile çiziliyor.',
'- Boss/dungeon: dungeon boss savaşında da yetenekler çalışır; boss için boss-damga kuralları aşağıda.',
'- **Karakter sprite standardı:** vampir 277×277 hücre. Efekt atlas standardı: 1024×512, 4×2, 256 hücre, siyah arka plan, additive.',
'','## 2. Kararlar','- 19 mevcut yetenek KORUNUR (görseller yeniden üretilmez). Yalnızca eksik kategorileri dolduran **15 yeni yetenek** eklenir. Toplam **%d yetenek**.'%(len(EXIST)+len(NEW)),
'- Mevcut atlaslar yeniden kullanılır: `cin_fb.webp` (Ateş Topu uçuş+isabet), `cin_met.webp` (Meteor Yağmuru düşüş+isabet).',
'- Her yeteneğin kendi rengi/şekli vardır; yalnızca renk değişimi YOK (ör. Buz Mızrağı kristal mızrak, Ateş Topu kuyruklu küre).','',
'## 3. Kategori dağılımı (toplam %d)'%(len(EXIST)+len(NEW)),'','| Kategori | Mevcut | Yeni | Toplam |','|---|---|---|---|']
for k,v in CATN.items():
    nn=len([s for s in NEW if s['cat']==k]);ee=len([1 for e in EXIST if e[2]==k])
    mp.append(f'| {k} — {v} | {ee} | {nn} | {ee+nn} |')
mp+=['','Not: mevcut yeteneklerin kategorisi etkilerine göre atanmıştır (ör. `thorn` = yavaşlatan tuzak → E). Mevcut `fog`, `pearl`, `icef` E kategorisinin kontrol yeteneklerini karşılıyor; bu yüzden E için yeni yetenek yerine **6 durum efekti** (donma, zehir, yanma, sersemletme, yavaşlama, savunma kırma) üretilir.','',
'## 4. Yeni yetenekler','','| ID | Ad | Kat. | Nadirlik | Element | Bekleme | Katsayı | Hedef | Ek etki |','|---|---|---|---|---|---|---|---|---|']
for s in NEW: mp.append(f"| {s['id']} | {s['tr']} | {s['cat']} | {s['rarity']} | {s['el']} | {s['cd']} sn | {s['m'] or '—'} | {s['tg'] or 'self'} | {s['eff']} |")
mp+=['','## 5. Denge kuralı','Mevcut tablodan çıkarılan saniye başı hasar katsayısı (A: tek hedef; B: hedef başı ×0.8, en çok 5 hedef): '+', '.join(f'{RN[i]} {PPS[i]}' for i in range(7))+'. Yeni yeteneğin `m` değeri = `pps(r) × cd`. Böylece nadirlik ve bekleme mevcut yeteneklerle aynı eğride kalır.','',
'## 6. Boss / PvP','- Boss: tüm hasar yetenekleri tam çalışır; sersemletme 0.5× süre, çekme (Girdap) uygulanmaz, Kutsal damga +%15 yerine +%10.','- PvP: kontrol süreleri %50, iyileştirme %70, dokunulmazlık 2 sn ile sınırlı.','',
'## 7. Toplam rakamlar','- Yetenek: **%d** (19 mevcut + 15 yeni)'%(len(EXIST)+len(NEW)),f'- Üretilecek görsel: **{tot_new} yeni yetenek görseli + {shared} ortak görsel (3 cast + 6 durum) = {tot_new+shared}** (mevcut atlaslarla karşılanan {len(REUSE)} görsel çıkarıldı)',f'- Opsiyonel ön izleme: {len(NEW)}×2 = {len(NEW)*2} (görsel onay içindir, oyunda kullanılmaz)','']
open(f'{OUT}/SKILL_MASTER_PLAN.md','w').write('\n'.join(mp))

# ---------- MANIFEST ----------
man=dict(sheet_cell=256,sheet_size=[1024,512],cast_cell=277,
 packing='Artifact dosya sınırı (512) nedeniyle her yeteneğin sheetleri TEK atlasta birleştirilir: a/sk/<id>.webp = sheetler dikey yığın (1024 x 512*N). İkonlar tek dosya a/sk/ik.webp (grid 160x160). Cast: a/sk/cast.webp. Durum: a/sk/st.webp.',
 skills=[])
for s in NEW:
    A=assets(s);man['skills'].append(dict(id=s['id'],atlas=f"a/sk/{s['id']}.webp",sheets=[dict(part=a,file=fn,row=i,reuse=REUSE.get((s['id'],a))) for i,(a,sz,fn) in enumerate([x for x in A if x[0]!='icon'])],icon=f"a/sk/ik.webp#{s['id']}"))
man['shared']=[dict(id='cast_single',file='cast_single.png',cell=277,frames=6),dict(id='cast_raise',file='cast_raise.png',cell=277,frames=8),dict(id='cast_slam',file='cast_slam.png',cell=277,frames=6)]+[dict(id=f'status_{i}',file=f'status_{i}_vfx.png') for i,_,_ in STATUS]
json.dump(man,open(f'{OUT}/SKILL_ASSET_MANIFEST.json','w'),ensure_ascii=False,indent=1)

# ---------- TIMELINES ----------
tl=['# SKILL_ANIMATION_TIMELINES.md','','Süreler milisaniye; t=0 tuşa basış/otomatik kullanım anı. Hasar yalnız isabet/tick anında uygulanır. Kullanım sırasında hero.cast kilidi; normal saldırı kesilir (iptal kuralı: ölüm/sersemleme animasyonu iptal eder).','']
for s in NEW:
    c=s['cat'];cs=s['cast'];i=s['id']
    tl+=[f"## {s['tr']} (`{i}`) — cast {cs} ms",'']
    if c=='A':
        fl=620 if i!='thunder_strike' else 120
        tl+=[f'- 0–{int(cs*.35)}: hazırlık (cast sheet kare 1-2), karakter eli açılır',f'- {int(cs*.35)}–{int(cs*.8)}: charge VFX (8 kare, 12 fps) elde',f'- {int(cs*.8)}: release VFX + projectile spawn (el çıkış noktası)',f'- {cs}–{cs+fl}: projectile hedefe uçar ({"gökten düşer" if i=="thunder_strike" else "sabit hız ~300 birim/sn"})',f'- {cs+fl}: **hasar uygulanır** ({s["hits"]} vuruş, vuruşlar arası 120 ms), impact VFX başlar, düşman hurt animasyonu + flash',f'- +{450}: impact sönümü, duman; efekt temizlenir',f'- {cs+fl+300}: karakter idle\'a döner','- Ek etki: '+s['eff'],'']
    elif c=='B':
        tl+=[f'- 0–{int(cs*.4)}: hazırlık + yere vurma/kaldırma cast',f'- {int(cs*.4)}: ground warning çemberi belirir (400 ms içinde dolar)',f'- {int(cs*.4)+400}: ana efekt başlar ({"meteorlar 150 ms arayla düşer" if i=="meteor_rain" else "alan açılır"})',f'- Hasar: {s["hits"]} vuruş, {"her meteor çarpışında" if i=="meteor_rain" else "her 300 ms tick"}',f'- Alan: genişlik 120, yükseklik 60 oyun birimi (KH() = karakter boyu/110 tabanlı), hedef sayısı ≤5',f'- Bitiş: dissolve 400 ms, efektler temizlenir, karakter idle','- Ek etki: '+s['eff'],'']
    else:
        tl+=[f'- 0–{cs}: cast_raise (kare 1-5), ayak altında magic circle (activation kare 1-2)',f'- {int(cs*.6)}: activation patlaması (kare 3-8)',f'- {cs}: etki uygulanır; loop_back + loop_front süre boyunca döngü',f'- Süre bitiminden 300 ms önce loop flicker, bitişte end VFX (8 kare)','- Etki: '+s['eff'],'']
open(f'{OUT}/SKILL_ANIMATION_TIMELINES.md','w').write('\n'.join(tl))
open(f'{OUT}/_stat.json','w').write(open('/tmp/skstat.json').read())

# ---------- INTEGRATION + CHECKLIST ----------
ip=['# SKILL_INTEGRATION_PLAN.md','',
'## Kısıt',
'Artifact dosya sınırı 512, şu an 511 dolu. Bu yüzden her yetenek için ayrı png/webp EKLENMEZ. Ham ChatGPT görselleri `assets_src/skills/` (git, artifact dışı) içinde tutulur; oyuna girecek paketler:',
'- `a/sk/ik.webp` — 15 yeni ikon, 160×160 hücre grid (4×4) → 1 dosya',
'- `a/sk/<id>.webp` — yetenek başına TEK atlas: sheetler dikey yığın (1024 × 512·N), 15 dosya',
'- `a/sk/cast.webp` — 3 cast sheet birleşik; `a/sk/st.webp` — 6 durum efekti birleşik',
'Toplam yeni artifact dosyası: 17. Önce eski 19 `bk_*.webp` ikonu tek `a/sk/ik0.webp` gridine birleştirilip 18 slot boşaltılır (kod `SKI(k)` çizim yardımcısı ile).','',
'## Atlas formatı',
'Hücre 256×256, 4×2, 8 kare, 12 fps (loop: charge/projectile/loop/persistent; once: release/impact/activation/end). Siyah arka plan → alpha = clip((max(r,g,b)-18)/90), un-premultiply; blend `lighter` (kül/duman/kaya parçaları gereken yerde `source-over`). Kare ankoru = hücre merkezi (pivot 0.5,0.5; projectile için baş sağda).','',
'## Motor işi (sırasıyla)',
'1. `NOSK` bayrağı `false`; NAR modunda genel yetenek çubuğu açılır, Kan İmparatorluğu ayrı buton olarak kalır (`NSKL` dokunulmaz).',
'2. `SKS` kataloğuna 15 kayıt eklenir (database.json → `m,cd,r,c:\'all\'`); `SKFX[id]` tablosu: `{atlas, parts:[{row,frames,fps,loop,blend,anchor,scale}]}`.',
'3. `skFxPlay(id,part,x,y,opts)`: havuzlu (en çok 24 aktif efekt, 8 projectile); kare hesabı `floor(t*fps)%n`; bittiğinde havuza döner.',
'4. Cast: hero sprite cast sheet (277 hücre) → `narCast(kind)` kilitli süre `cast` ms; spawn noktası cast bölümünde yazan oran.',
'5. Hasar anı: A=projectile varışı, B=tick/çarpışma, C/D=cast sonu. Mevcut `castSk` hasar yolu aynen kullanılır (BKM, kritik, boss kuralı).',
'6. Durum efektleri: düşmana `E.st={freeze,poison,burn,stun,slow,defbreak}` bayrakları → `st.webp` döngüsü; tick hasarı mevcut dot sistemi.',
'7. Otomatik kullanım: mevcut OTO düğmesi, hazır olan en yüksek nadirlik sırası.',
'8. Temizlik: dunExit/ölüm/sahne değişiminde havuz boşaltılır.',
'','## Mobil performans','Aynı anda en çok 24 efekt, projectile ≤8, atlas ilk kullanımda lazy-load + `sw.js` önbellek listesi, hücre ölçeği KH() ile; düşük cihazda B efekt kare hızı 8 fps.','',
'## Üretim akışı (ChatGPT, tarayıcı)','Her prompt ayrı sohbet satırında; çıktı indirilir → 2:1 kırp → 1024×512 → hücre ortalama (python) → atlas birleştir → önizleme sayfasında doğrula → oyuna koy → test → sürüm.','']
open(f'{OUT}/SKILL_INTEGRATION_PLAN.md','w').write('\n'.join(ip))
ck=['# SKILL_ASSET_CHECKLIST.md','','Durum: [ ] bekliyor · [x] üretildi/oyunda','','## Ortak','- [ ] cast_single.png (vampir referansı gerekli)','- [ ] cast_raise.png','- [ ] cast_slam.png']
ck+=[f'- [ ] status_{i}_vfx.png' for i,_,_ in STATUS]
for s in NEW:
    ck+=['',f"## {s['tr']} (`{s['id']}`)"]
    for a,sz,fn in assets(s):
        r=REUSE.get((s['id'],a))
        ck.append(f"- [{'x' if r else ' '}] {fn}"+(f' — mevcut: {r}' if r else ''))
    ck+=[f"- [ ] {s['id']}_preview.png",f"- [ ] {s['id']}_preview.gif",f"- [ ] {s['id']}_skill_config.json (otomatik)"]
open(f'{OUT}/SKILL_ASSET_CHECKLIST.md','w').write('\n'.join(ck))
