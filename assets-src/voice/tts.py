# Speaks a line with the open Kokoro voice (Apache-2.0), offline, at build time only.
import numpy as np, os
from kokoro_onnx import Kokoro
M=os.environ.get('KOKORO',os.path.join(os.path.dirname(os.path.abspath(__file__)),'../dl'))
_k=None
def k():
    global _k
    if _k is None: _k=Kokoro(f'{M}/kokoro.onnx',f'{M}/voices.bin')
    return _k
def style(mix):
    s=0
    for n,w in mix.items(): s=s+k().get_voice_style(n)*w
    return s.astype(np.float32)
def say(text,mix,speed=1.0,lang='en-gb',phon=False):
    y,sr=k().create(text,voice=style(mix),speed=speed,lang=lang,is_phonemes=phon)
    return np.asarray(y,np.float64),sr
