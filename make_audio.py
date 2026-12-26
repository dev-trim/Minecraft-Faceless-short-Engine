import numpy as np, wave
from pathlib import Path
from scipy import signal
sr=48000; dur=54.2; n=int(sr*dur); t=np.arange(n)/sr
rng=np.random.default_rng(91)
# Original quiet cinematic 8-bit/synth underscore, evolving four-chord pad with softly plucked notes
music=np.zeros(n)
notes=[[110,164.81,220],[82.41,123.47,164.81],[98,146.83,196],[73.42,110,146.83]]
for bar in range(14):
 start=bar*4; mask=(t>=start)&(t<min(start+4,dur)); u=t[mask]-start
 chord=notes[bar%4]; pad=sum(np.sin(2*np.pi*f*u+0.2*np.sin(u*0.7))*0.12 for f in chord)
 env=np.minimum(u/0.5,1)*np.minimum((4-u)/0.7,1)
 music[mask]+=pad*env
 for beat in range(4):
  ti=start+beat
  if ti>=dur: continue
  ix=int(ti*sr); length=min(int(.55*sr),n-ix); q=np.arange(length)/sr
  music[ix:ix+length]+=.045*np.sin(2*np.pi*(chord[beat%3]*2)*q)*np.exp(-q*7)
# gentle filtered noise swells as ambience
noise=signal.sosfilt(signal.butter(2,700,btype='lowpass',fs=sr,output='sos'),rng.normal(0,1,n))
music+=noise*.008
# event bed, synthesized original effects. Every event starts on scene beats and sits below narration.
fx=np.zeros(n)
def add(at, sig, gain=1):
 i=int(at*sr); m=min(len(sig),n-i)
 if m>0: fx[i:i+m]+=sig[:m]*gain
# bow draw + twang arrow + impact / disc sparkle
for at,f in [(8.4,440),(9.2,660)]:
 q=np.arange(int(.35*sr))/sr; add(at,np.sin(2*np.pi*f*q)*np.exp(-q*10),.15)
q=np.arange(int(.18*sr))/sr; add(10,np.sin(2*np.pi*(900-500*q)*q)*np.exp(-q*15),.12)
q=np.arange(int(.4*sr))/sr; add(12,np.sin(2*np.pi*523*q)*np.exp(-q*7),.1); add(12.35,np.sin(2*np.pi*784*q)*np.exp(-q*7),.07)
# Enderman low airy drone and teleport-like soft sparkle
for at in [15.1,20.8]:
 q=np.arange(sr)/sr; hiss=signal.sosfilt(signal.butter(2,[450,1800],btype='bandpass',fs=sr,output='sos'),rng.normal(0,1,sr)); add(at,hiss*np.sin(np.pi*q)**2,.025)
# Cat meow as modulated harmonics, creeper retreat chirp
q=np.arange(int(.8*sr))/sr; meow=(np.sin(2*np.pi*(620-240*q)*q)+.3*np.sin(2*np.pi*(1240-480*q)*q))*np.sin(np.pi*q/.8)**1.4; add(25.2,meow,.11)
# Honey slide friction, Nether wind, explosion layered noise and low thump
for at,d in [(33,3.5),(37.4,1.1)]:
 q=np.arange(int(d*sr))/sr; nn=signal.sosfilt(signal.butter(2,[180,900],btype='bandpass',fs=sr,output='sos'),rng.normal(0,1,len(q))); add(at,nn*np.sin(np.pi*q/d)**2,.035)
q=np.arange(int(2.2*sr))/sr; boom=signal.sosfilt(signal.butter(2,240,btype='lowpass',fs=sr,output='sos'),rng.normal(0,1,len(q)))*np.exp(-q*2.6); add(43.0,boom,.28)
q=np.arange(int(1.2*sr))/sr; rumble=np.sin(2*np.pi*(48-25*q)*q)*np.exp(-q*3); add(43,rumble,.35)
# whoosh transitions
for at in [0,15,24,31,40,50]:
 d=.65; q=np.arange(int(d*sr))/sr; w=signal.sosfilt(signal.butter(2,[500,6000],btype='bandpass',fs=sr,output='sos'),rng.normal(0,1,len(q))); add(at,w*np.sin(np.pi*q/d)**2,.018)
# voice aware music ducking based on short envelope, keeps peak well under VO
voicepath=Path('projects/minecraft-secrets/audio/vo.wav')
with wave.open(str(voicepath),'rb') as w:
 ch=w.getnchannels(); raw=np.frombuffer(w.readframes(w.getnframes()),dtype='<i2').astype(np.float32)/32768
 if ch>1: raw=raw.reshape(-1,ch).mean(axis=1)
voice=np.zeros(n); voice[:min(n,len(raw))]=raw[:n]
block=2400; rms=np.array([np.sqrt(np.mean(voice[i:i+block]**2)+1e-8) for i in range(0,n,block)])
gain=1/(1+7*rms); gain=np.repeat(gain,block)[:n]
mix=voice + music*gain*.45 + fx
mix=np.tanh(mix*1.12)*.88
st=np.stack([mix,mix],axis=0)
out=Path('out/minecraft-secrets/final/stems'); out.mkdir(parents=True,exist_ok=True)
with wave.open(str(out/'mix.wav'),'wb') as w:
 w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr); w.writeframes((st.T.clip(-1,1)*32767).astype('<i2').tobytes())
print('wrote original synthesized score and effects with VO-ducking:',out/'mix.wav')
