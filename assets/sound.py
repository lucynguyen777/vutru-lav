"""Offline 48 kHz synthesized foley, ambiences and interface effects."""
from dataclasses import dataclass
import math
import numpy as np

RATE=48_000
TAU=2*np.pi


@dataclass(frozen=True)
class Cue:
    duration: float
    tones: tuple=()
    noise: tuple=()
    hits: tuple=()
    peak: float=-15


# Tone: initial/final Hz, in/out time as fractions, gain, modulation rate.
# Noise: spectral peak, spread in Hz, gain, amplitude modulation, slope direction.
# Hit: relative onset, center frequency, decay in seconds, gain, ringing frequency.
CUES=(
    Cue(3.2,((44,47,0,1,.7,.2),(67,65,.08,1,.36,.31)),((150,125,.36,.54,0),)),
    Cue(2.5,((80,42,.07,.87,.38,.3),),((560,415,.84,.4,-1),)),
    Cue(.76,((520,600,.09,.36,.62,1),(730,710,.42,.83,.52,2)),peak=-18),
    Cue(2.9,((57,53,.1,.95,.8,2.32),(93,92,.2,.91,.25,2.32)),((110,75,.26,2.32,0),)),
    Cue(2.4,((78,169,0,1,.78,0),(113,248,.18,.99,.37,.7)),((440,300,.24,.2,1),)),
    Cue(2.6,((55,35,0,1,.85,.27),(105,62,.06,.93,.31,.8)),((88,79,.39,.3,-1),)),
    Cue(1.21,((390,400,.06,.18,.52,0),(405,414,.29,.44,.50,0),(423,432,.53,.68,.48,0),(449,443,.77,.92,.43,0)),peak=-17),
    Cue(1.77,((180,760,.05,.96,.69,5.4),(251,920,.16,.85,.22,2.8)),((490,240,.26,6.6,1),),peak=-17),
    Cue(.66,((440,438,.02,.84,.54,0),(661,659,.09,.79,.28,0)),peak=-19),
    Cue(.90,((315,315,.05,.78,.51,0),(472,467,.16,.83,.35,0),(624,615,.22,.74,.13,0)),peak=-19),
    Cue(4.0,noise=((440,330,.74,.44,0),(900,680,.19,.25,0))),
    Cue(3.8,noise=((255,175,.66,1.24,0),(900,610,.52,.73,0),(1900,600,.26,1.8,0))),
    Cue(3.6,noise=((1700,980,.48,2.71,0),(3400,1900,.33,.47,0)),
        hits=tuple((.04+j*.039,1980+(j*739)%2100,.014,.21,0) for j in range(22)),peak=-18),
    Cue(4.2,noise=((350,250,.89,.45,0),(930,630,.40,.81,0))),
    Cue(3.8,noise=((770,660,.49,2.13,0),(1430,830,.56,3.8,0)),
        hits=tuple((.05+j*.056,670+(j*517)%1200,.043,.14,520+(j*97)%450) for j in range(16))),
    Cue(1.7,noise=((1450,930,.11,.7,0),),
        hits=((.18,1460,.083,.69,1840),(.40,2290,.061,.37,1177),(.64,2610,.060,.51,2100),(.76,1300,.08,.38,700))),
    Cue(2.06,noise=((310,239,.30,.8,-1),),
        hits=((.21,530,.17,.69,240),(.37,1580,.12,.41,953),(.51,460,.25,.62,156),(.68,920,.084,.33,450))),
    Cue(2.4,noise=((230,160,.27,.82,0),),
        hits=tuple((.11+j*.112,210+j*41,.10,.32,(260+j*53)) for j in range(7))),
    Cue(4.0,((64,57,.05,.90,.26,.72),),((310,195,.77,.72,0),(680,400,.30,1.6,0))),
    Cue(3.0,noise=((550,510,.61,1.38,0),(1380,440,.18,3.3,0)),
        hits=((.28,620,.11,.23,0),(.48,790,.084,.18,0),(.63,450,.12,.36,0))),
    Cue(2.5,noise=((310,225,.44,2.52,-1),),
        hits=tuple((.10+j*.127,390-j*23,.085,.46-j*.04,96+j*15) for j in range(6))),
    Cue(1.43,noise=((850,780,.24,.7,-1),),
        hits=((.23,640,.12,.88,134),(.31,1333,.069,.54,357),(.42,1840,.146,.37,408),(.68,650,.077,.34,165))),
    Cue(3.1,((42,33,0,1,.55,2.0),),((125,92,.76,2.21,0),(330,294,.32,.9,0))),
    Cue(3.1,((53,37,.05,.94,.34,.78),),((390,380,.96,.8,-1),(830,785,.25,.57,0)),
        ((.23,171,.24,.49,72),(.54,122,.22,.48,64))),
    Cue(.94,noise=((190,140,.12,.7,0),),hits=((.27,410,.122,.7,148),(.44,970,.046,.21,0)),peak=-18),
    Cue(1.6,((129,146,.14,.78,.25,12),),((550,130,.30,9.3,0),),
        ((.19,760,.095,.68,301),(.46,550,.077,.56,302),(.68,700,.089,.45,425))),
    Cue(1.65,((135,252,.08,.57,.65,12),(246,114,.60,.9,.38,12),(265,377,.11,.89,.15,14)),
        ((850,480,.22,11.2,0),)),
    Cue(3.8,((112,114,.04,.95,.62,7.0),(225,227,.08,.95,.26,7.0),(335,339,.10,.87,.14,7.0)),
        ((293,220,.28,6.9,0),)),
    Cue(.56,hits=((.20,1420,.041,.79,640),(.56,1115,.062,.41,402)),peak=-21),
    Cue(1.95,((270,285,.10,.34,.56,8.6),(379,379,.41,.51,.49,0),(524,523,.61,.81,.63,0)),
        ((650,320,.22,13,0),),peak=-18),
    Cue(1.41,noise=((310,260,.36,11.9,0),),
        hits=((.16,871,.051,.49,361),(.33,752,.052,.41,320),(.57,591,.081,.40,246),(.72,442,.070,.32,244))),
    Cue(.94,noise=((890,420,.17,.5,0),),
        hits=((.27,1470,.12,.51,982),(.42,2015,.087,.33,1614),(.47,690,.064,.31,458)),peak=-19),
    Cue(2.1,((93,146,.12,.8,.61,8.5),),((470,340,.36,6.5,0),),
        ((.15,740,.112,.48,203),(.77,480,.112,.56,190))),
    Cue(2.10,((510,510,.12,.25,.54,0),(605,605,.32,.43,.59,0),(605,583,.56,.80,.39,0)),
        ((790,750,.26,10.2,0),),peak=-20),
    Cue(4.0,noise=((460,260,.60,.31,0),(1170,880,.27,2.7,0),(2200,620,.12,.66,0)),
        hits=((.22,1220,.11,.17,0),(.69,1455,.13,.16,0)),peak=-19),
    Cue(4.2,((61,65,.03,.95,.42,.41),),((270,218,.63,.49,0),(611,311,.31,1.87,0)),peak=-18),
    Cue(1.86,((157,255,.05,.91,.59,.46),(239,317,.15,.86,.37,.30)),((598,345,.26,.4,1),),peak=-19),
    Cue(1.37,((320,327,.06,.70,.45,0),(485,475,.18,.82,.48,0),(626,620,.30,.91,.28,0)),peak=-18),
    Cue(2.35,((194,148,.04,.92,.54,.4),(293,223,.18,.88,.29,.37)),
        ((390,260,.50,.62,-1),),peak=-18),
    Cue(3.1,((131,131,.02,.97,.64,.28),(196,195,.19,.87,.32,.30),(262,260,.21,.78,.21,.36)),
        ((193,120,.15,.24,0),),peak=-19),
)


def fade(time, start, end, rise=.28):
    phase=np.clip((time-start)/(end-start),0,1)
    shape=np.minimum(phase/rise,(1-phase)/(1-rise))
    return np.sin(np.pi/2*np.clip(shape,0,1))**1.5


def band(rng, count, center, width):
    bins=np.fft.rfftfreq(count,1/RATE)
    spectrum=np.fft.rfft(rng.normal(0,1,count))
    spectral=np.exp(-.5*((bins-center)/width)**2)*np.minimum(1,bins/50)
    signal=np.fft.irfft(spectrum*spectral,count)
    return signal/max(np.std(signal)*3,1e-6)


def synthesize(n):
    cue=CUES[n-1]
    count=round(cue.duration*RATE)
    time=np.arange(count)/RATE
    progress=time/cue.duration
    rng=np.random.default_rng(1343+n)
    sound=np.zeros((count,2))
    for a,b,start,end,gain,modulation in cue.tones:
        t=np.clip(time-start*cue.duration,0,(end-start)*cue.duration)
        phase=TAU*(a*t+.5*(b-a)*t*t/((end-start)*cue.duration))
        envelope=fade(progress,start,end)
        for channel in range(2):
            wave=(np.sin(phase+.12*channel)+.16*np.sin(phase*2.01+.4*channel))
            mod=(.77+.23*np.cos(TAU*modulation*time+.5*channel))
            sound[:,channel]+=gain*envelope*wave*mod
    for center,width,gain,modulation,direction in cue.noise:
        for channel in range(2):
            low=band(rng,count,center*.63,width*.65)
            high=band(rng,count,center*1.63,width*1.15)
            mix=(progress if direction==1 else 1-progress) if direction else .39
            mod=.68+.32*np.sin(TAU*modulation*time+.71*channel)
            envelop=np.sin(np.pi*progress)**.49
            sound[:,channel]+=gain*envelop*(low*(1-mix)+high*mix)*mod
    for start,center,decay,gain,ring in cue.hits:
        length=min(round(decay*6*RATE),count-round(start*count))
        t=np.arange(length)/RATE
        env=np.minimum(t/.008,1)*np.exp(-t/decay)
        start_sample=round(start*count)
        for channel in range(2):
            signal=band(rng,length,center,center*.62)
            if ring:
                signal=.51*signal+.49*np.sin(TAU*(ring*t-.8*ring*t*t)+.23*channel)
            sound[start_sample:start_sample+length,channel]+=gain*env*signal
    attack=np.minimum(time/.035,1)
    release=np.minimum((cue.duration-time)/.065,1)
    sound*=((np.sin(np.pi/2*attack)*np.sin(np.pi/2*release))**2)[:,None]
    sound[-1]=0
    peak=np.max(abs(sound))
    return np.rint(sound/peak*10**(cue.peak/20)*32767).astype('<i2')
