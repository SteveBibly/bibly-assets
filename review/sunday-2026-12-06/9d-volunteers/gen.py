import subprocess,glob,os
CH=glob.glob(os.path.expanduser("~/.cache/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell"))[0]
RED,BLK,PAPER="#d7261e","#0d0d0d","#f5f2ec"
def css(W,H): return f"""<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@600;700&family=Inter:wght@400;500;600;700&display=block" rel="stylesheet"><style>
*{{margin:0;padding:0;box-sizing:border-box}}html,body{{width:{W}px;height:{H}px;overflow:hidden;background:{BLK};font-family:Inter,'Noto Sans CJK HK',sans-serif;color:{PAPER}}}
.ph{{position:absolute;inset:0;background-size:cover;background-position:var(--pos,center)}}
.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(13,13,13,.6) 0%,rgba(13,13,13,0) 22%,rgba(13,13,13,0) 38%,rgba(13,13,13,.9) 66%,{BLK} 100%)}}
.wrap{{position:absolute;inset:0;padding:60px;display:flex;flex-direction:column}}
.top{{display:flex;justify-content:space-between;align-items:center}}.lock{{display:flex;align-items:center;gap:16px;font-family:Unbounded;font-weight:600;font-size:24px;letter-spacing:.04em}}.lock img{{height:74px}}
.pill{{font-weight:700;font-size:18px;letter-spacing:.12em;text-transform:uppercase;border:2px solid rgba(245,242,236,.6);border-radius:999px;padding:10px 20px;background:rgba(13,13,13,.35)}}
.body{{margin-top:auto}}.tag{{display:inline-block;background:{RED};color:#fff;font-weight:700;font-size:20px;letter-spacing:.14em;text-transform:uppercase;padding:9px 18px;border-radius:6px}}
h1{{font-family:Unbounded;font-weight:700;font-size:92px;line-height:1.02;letter-spacing:-.02em;margin-top:22px}}h1 .r{{color:{RED}}}
.zh{{font-family:'Noto Sans CJK HK';font-weight:700;font-size:42px;margin-top:18px;color:#e6e0d6}}
.sub{{font-size:29px;line-height:1.38;font-weight:500;color:#ddd6cb;margin-top:18px;max-width:920px}}
.zs{{font-family:'Noto Sans CJK HK';font-size:26px;line-height:1.45;color:#cfc8bc;margin-top:10px;max-width:920px}}
.list{{margin-top:24px;display:flex;flex-direction:column;gap:12px}}.it{{background:rgba(13,13,13,.62);border-left:6px solid {RED};padding:14px 20px;font-size:26px;font-weight:600;line-height:1.3}}.it b{{display:block;font-family:Unbounded;font-size:17px;color:{RED};letter-spacing:.08em;text-transform:uppercase;margin-bottom:4px}}.it span{{font-family:'Noto Sans CJK HK';font-weight:500;font-size:22px;color:#cfc8bc;display:block;margin-top:2px}}
.foot{{display:flex;justify-content:space-between;align-items:center;margin-top:34px;padding-top:24px;border-top:1.5px solid rgba(245,242,236,.25)}}.url{{background:{RED};color:#fff;font-weight:700;font-size:25px;border-radius:999px;padding:16px 30px}}.sl{{font-family:Unbounded;font-size:17px;letter-spacing:.14em;text-transform:uppercase;color:rgba(245,242,236,.75)}}
.sz{{height:330px;margin-top:30px;border:3px dashed rgba(245,242,236,.0);display:flex;align-items:flex-start;justify-content:center;font-size:24px;font-weight:600;letter-spacing:.06em;color:rgba(245,242,236,.8)}}
</style>"""
top=lambda p:f'<div class="top"><div class="lock"><img src="medallion_clean_white.png">THE 9 DRAGONS</div><div class="pill">{p}</div></div>'
def foot(u="Link in bio"): return f'<div class="foot"><div class="url">{u}</div><div class="sl">Every runner needs a crew.</div></div>'
def slide(img,pos,pill,inner,u="Link in bio"):
    return f'<div class="ph" style="background-image:url({img});--pos:{pos}"></div><div class="sh"></div><div class="wrap">{top(pill)}<div class="body">{inner}</div>{foot(u)}</div>'
def story(img,pos,pill,inner):
    return f'<div class="ph" style="background-image:url({img});--pos:{pos}"></div><div class="sh"></div><div class="wrap" style="padding-top:150px">{top(pill)}<div class="body">{inner}</div><div class="sz">Tap the link to sign up · 撳連結報名</div></div>'
C={};S={}
C['1']=slide('finish_champion.jpg','50% 30%','26–28 Feb 2027','<span class="tag">Crew 2027</span><h1>Volunteer<br>sign-ups are <span class="r">open.</span></h1><div class="zh">義工招募開始</div><div class="sub">Every runner on the ridgeline needs a crew. Pick a checkpoint, pick a shift.</div>')
C['2']=slide('road_dawn_solo.jpg','50% 40%','Where we need you','<span class="tag">Biggest gaps</span><h1 style="font-size:76px">The night shift.</h1><div class="zh">通宵 50 英里檢查站</div><div class="list"><div class="it"><b>Start · Tai Tong</b>Fri 9 PM – 12:30 AM<span>起點大棠　星期五晚上 9 時至凌晨 12:30</span></div><div class="it"><b>CP1 · Tai Mo Shan</b>Overnight into Saturday<span>大帽山　通宵</span></div><div class="it"><b>CP3 · Kadoorie Farm</b>Overnight into Saturday<span>嘉道理農場　通宵</span></div></div>')
C['3']=slide('rules_ridge_runner.jpg','50% 35%','Course crew','<span class="tag">Trail runners wanted</span><h1 style="font-size:80px">Mark it. Run it.<br><span class="r">Sweep it.</span></h1><div class="zh">賽道組：插旗、先頭跑、收隊</div><div class="sub">Course marking, forerunning and sweeping, in teams of two. Most places are still open.</div><div class="zs">兩人一組上山，大部分名額仲未滿。</div>')
C['4']=slide('dragons_ridge_city.jpg','50% 40%','Sign up in 2 minutes','<span class="tag">What you get</span><div class="list"><div class="it">Volunteer T-shirt<span>義工 T 恤</span></div><div class="it">Confirmation email and calendar invite<span>確認電郵同日曆邀請</span></div><div class="it">A WhatsApp group for your checkpoint before race day<span>賽前加入所屬檢查站 WhatsApp 群組</span></div></div><div class="sub" style="margin-top:26px">Come on your own, with friends, or bring your club, company or school to run a whole checkpoint.</div><div class="zs">一個人、同朋友，或者成個團隊包一個檢查站都得。</div>')
S['tue']=story('road_redvest.jpg','45% 50%','Crew 2027','<span class="tag">Gap of the week</span><h1 style="font-size:96px">Start crew.<br><span class="r">Tai Tong.</span></h1><div class="zh">起點大棠</div><div class="sub" style="font-size:36px">Fri 26 Feb · 9 PM – 12:30 AM</div><div class="sub">Send the 50 Miles runners off into the night.</div><div class="zs">星期五晚上 9 時至凌晨 12:30，送 50 英里跑手出發。</div>')
S['thu']=story('dragons_summit_rocky.jpg','6% 30%','Crew 2027','<span class="tag">Gap of the week</span><h1 style="font-size:96px">Course<br><span class="r">crew.</span></h1><div class="zh">賽道組</div><div class="sub" style="font-size:36px">Marking · Forerunning · Sweeping</div><div class="sub">Trail runners in teams of two. Most places are still open.</div><div class="zs">插旗、先頭跑、收隊。兩人一組，大部分名額仲未滿。</div>')
S['sat']=story('dragons_statue_ridge.jpg','45% 40%','Crew 2027','<span class="tag">Gap of the week</span><h1 style="font-size:96px">CP1<br><span class="r">Tai Mo Shan.</span></h1><div class="zh">CP1 大帽山</div><div class="sub" style="font-size:36px">Overnight · 50 Miles</div><div class="sub">Keep runners moving on Hong Kong\'s highest mountain, through the night.</div><div class="zs">喺香港最高嘅山上通宵撐住跑手。</div>')
S['spare-cp3']=story('trail_woman.jpg','27% 40%','Crew 2027','<span class="tag">Gap of the week</span><h1 style="font-size:96px">CP3<br><span class="r">Kadoorie Farm.</span></h1><div class="zh">CP3 嘉道理農場</div><div class="sub" style="font-size:36px">Overnight · 50 Miles</div><div class="sub">Water, food and a calm word for runners in the dark.</div><div class="zs">通宵為跑手補給打氣。</div>')
S['spare-morning']=story('dragons_misty_rock.jpg','33% 30%','Crew 2027','<span class="tag">Gap of the week</span><h1 style="font-size:88px">Saturday<br><span class="r">morning.</span></h1><div class="zh">CP5 鹿頸　CP6 新娘潭</div><div class="sub" style="font-size:36px">CP5 Luk Keng · CP6 Bride\'s Pool</div><div class="sub">Morning shifts as the 50 Miles field comes through.</div><div class="zs">星期六早更，迎接 50 英里跑手。</div>')
S['spare-shatin']=story('dragons_radar_ridge.jpg','60% 40%','Crew 2027','<span class="tag">Gap of the week</span><h1 style="font-size:88px">Sunday<br><span class="r">Shatin Pass.</span></h1><div class="zh">CP6 沙田坳</div><div class="sub" style="font-size:36px">Sunday afternoon · 50 km</div><div class="sub">Crew the late checkpoint on the classic 50 km.</div><div class="zs">星期日下午，50 公里賽事檢查站。</div>')
def render(name,html,W,H):
    h=f"{os.getcwd()}/{name}.html";open(h,"w").write("<html><head><meta charset='utf-8'>"+css(W,H)+"</head><body>"+html+"</body></html>")
    subprocess.run([CH,"--headless","--no-sandbox","--disable-gpu","--hide-scrollbars",f"--window-size={W},{H}","--virtual-time-budget=6000",f"--screenshot={os.getcwd()}/{name}.png","file://"+h],capture_output=True)
for k,s in C.items(): render(f'9d-crew-launch-{k}',s,1080,1350)
for k,s in C.items(): render(f'9d-crew-launch-fb-{k}',s.replace('>Link in bio<','>the9dragons.asia/9d-crew-4xiygm<'),1080,1350)
for k,s in S.items(): render(f'9d-crew-story-{k}',s,1080,1920)
from PIL import Image
ims=[Image.open(f'9d-crew-launch-{k}.png').convert('RGB') for k in C]
sh=Image.new('RGB',(540*4+50,675+20),'white')
for i,im in enumerate(ims): sh.paste(im.resize((540,675)),(10+i*550,10))
sh.save('9d-crew-launch-preview.jpg',quality=86)
ims=[Image.open(f'9d-crew-story-{k}.png').convert('RGB') for k in S]
sh=Image.new('RGB',(405*6+70,720+20),'white')
for i,im in enumerate(ims): sh.paste(im.resize((405,720)),(10+i*415,10))
sh.save('9d-crew-stories-preview.jpg',quality=86)
