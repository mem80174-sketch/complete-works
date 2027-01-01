import json, subprocess, re, os, hashlib
os.chdir('/workspace/scripture-film-production')
W='work'; O='output'; os.makedirs(f'{W}/clips',exist_ok=True); os.makedirs(O,exist_ok=True)
verses=json.load(open('pilot-script.json'))['verses']
def dur(p): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p],capture_output=True,text=True).stdout)
def speech_end(p):
    err=subprocess.run(['ffmpeg','-i',p,'-af','silencedetect=n=-45dB:d=0.25','-f','null','-'],capture_output=True,text=True).stderr
    starts=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',err)]
    d=dur(p); tail=[s for s in starts if s>d-1.0]
    return min(tail) if tail else d
lead={'1':1.5,'2':1.2,'3':1.0,'4':1.0,'5':1.0}
info={}
for k in verses:
    v=f'{W}/raw/v0{k}.mp4'; a=f'{W}/audio/v{k}.wav'
    D=dur(v); A=dur(a); se=speech_end(a); L=lead[k]
    assert L+A<=D-0.2, (k,L,A,D)
    out=f'{W}/clips/v{k}.mp4'
    fd=D-0.35
    # narration delayed by L; synthesized low ambient pad (sine chord) at about -26 dB under voice
    flt=(f"[0:v:0]scale=1280:720,fps=24,format=yuv420p,fade=t=in:st=0:d=0.35,fade=t=out:st={fd:.2f}:d=0.35[v];"
         f"[1:a]adelay={int(L*1000)}|{int(L*1000)},apad,atrim=0:{D:.3f},aformat=sample_rates=48000:channel_layouts=stereo[n];"
         f"aevalsrc='0.035*sin(2*PI*110*t)+0.025*sin(2*PI*164.81*t)+0.02*sin(2*PI*220*t)*(0.6+0.4*sin(2*PI*0.1*t))':s=48000:d={D:.3f},aformat=channel_layouts=stereo,afade=t=in:d=0.8,afade=t=out:st={D-0.8:.2f}:d=0.8[p];"
         f"[n][p]amix=inputs=2:normalize=0,atrim=0:{D:.3f}[a]")
    subprocess.run(['ffmpeg','-v','error','-y','-i',v,'-i',a,'-filter_complex',flt,'-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-preset','medium','-c:a','aac','-b:a','160k','-t',f'{D:.3f}',out],check=True)
    info[k]=dict(clip=out,dur=round(dur(out),3),start=L,end=round(L+se,3),raw=D)
    print(k,info[k])
def ts(t):
    h=int(t//3600); m=int(t%3600//60); s=t%60
    return f"{h:02d}:{m:02d}:{s:06.3f}"
def wrap(text,n=60):
    words=text.split(); lines=[]; cur=''
    for w in words:
        if len(cur)+len(w)+1>n and cur: lines.append(cur); cur=w
        else: cur=(cur+' '+w).strip()
    lines.append(cur); return lines
def build(name, ks, title):
    lst=f'{W}/clips/{name}.txt'
    open(lst,'w').write(''.join(f"file '{os.path.abspath(info[k]['clip'])}'\n" for k in ks))
    vtt=f'{O}/{name}.vtt'; cues=[]; off=0.0
    body=['WEBVTT','','NOTE '+title+'. Source: KJV (getBible kjva module). Artistic dramatization; visuals are AI-generated illustrations, not literal scripture evidence. Narration: synthetic voice (Piper en_US-ryan-high).','']
    for k in ks:
        s=off+info[k]['start']; e=off+info[k]['end']
        cues.append(dict(verse=int(k),start=round(s,3),end=round(e,3),text=verses[k]))
        txt=verses[k]
        # long verses: one caption block per sentence/clause (never mid-phrase), timed by character share
        parts=[x.strip() for x in re.split(r'(?<=[.;])\s+',txt)] if len(txt)>80 else [txt]
        if len(parts)>2: parts=[' '.join(parts[:-1]),parts[-1]]
        chunks=[wrap(x) for x in parts]
        total=sum(len(' '.join(c)) for c in chunks); t=s
        for ci,c in enumerate(chunks):
            span=(e-s)*len(' '.join(c))/total; t2=e if ci==len(chunks)-1 else t+span
            body+= [f'gen1-{k}-{ci+1}', f'{ts(t)} --> {ts(t2)}', *c, '']; t=t2
        off+=info[k]['dur']
    open(vtt,'w').write('\n'.join(body))
    mp4=f'{O}/{name}.mp4'
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-i',vtt,'-map','0','-map','1','-c','copy','-c:s','mov_text','-metadata:s:s:0','language=eng','-metadata','title='+title,mp4],check=True)
    return dict(file=mp4,vtt=vtt,duration=round(dur(mp4),3),cues=cues)
res={}
res['genesis-1-1-2']=build('genesis-1-1-2',['1','2'],'Genesis 1:1-2 (KJV)')
res['genesis-1-3-5']=build('genesis-1-3-5',['3','4','5'],'Genesis 1:3-5 (KJV)')
res['full']=build('genesis-1-1-5-pilot',['1','2','3','4','5'],'Genesis 1:1-5 (KJV) pilot')
for k in info: info[k]['sha256']=hashlib.sha256(open(info[k]['clip'],'rb').read()).hexdigest()
json.dump(dict(info=info,res=res),open(f'{W}/build-result.json','w'),indent=1)
print(json.dumps(res,indent=1))

# burned-in caption version of the full pilot for easy viewing
subprocess.run(['ffmpeg','-v','error','-y','-i',f'{O}/genesis-1-1-5-pilot.mp4','-vf',f"subtitles={O}/genesis-1-1-5-pilot.vtt:force_style='FontName=Lato,FontSize=20,PrimaryColour=&H00F5F5F5,OutlineColour=&H80000000,BorderStyle=1,Outline=1.2,Shadow=0,MarginV=36'",'-map','0:v','-map','0:a','-c:v','libx264','-crf','19','-c:a','copy',f'{O}/genesis-1-1-5-pilot-captioned.mp4'],check=True)
