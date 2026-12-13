#!/usr/bin/env python3
"""Leitor mínimo de arquivos RDA V2.2 (Anno 1800)."""
import struct, sys, zlib, fnmatch, os

def blocks(f):
    f.seek(0); magic=f.read(18)
    assert magic==b'Resource File V2.2', magic
    f.seek(18+766); nxt,=struct.unpack('<Q',f.read(8))
    size=os.fstat(f.fileno()).st_size
    while nxt < size:
        f.seek(nxt)
        flags,n,dsize,dusize,nn=struct.unpack('<IIQQQ',f.read(32))
        yield nxt,flags,n,dsize,dusize
        nxt=nn

def entries(path):
    with open(path,'rb') as f:
        for off,flags,n,dsize,dusize in blocks(f):
            if flags & 8: continue  # deleted
            f.seek(off-dsize); d=f.read(dsize)
            if flags & 2: raise SystemExit('bloco criptografado, não suportado')
            if flags & 1: d=zlib.decompress(d)
            mr=None
            if flags & 4:
                f.seek(off-dsize-16); cs,us=struct.unpack('<QQ',f.read(16))
                mr=(off-dsize-16-cs,cs,us)
            for i in range(n):
                e=d[i*560:(i+1)*560]
                name=e[:520].decode('utf-16le',errors='replace').split('\0')[0]
                o,cs,fs,ts,_=struct.unpack('<QQQQQ',e[520:])
                yield name,dict(off=o,cs=cs,fs=fs,flags=flags,mr=mr)

def read(path,info):
    with open(path,'rb') as f:
        if info['mr']:
            mo,cs,us=info['mr']; f.seek(mo); buf=f.read(cs)
            if info['flags']&1: buf=zlib.decompress(buf)
            return buf[info['off']:info['off']+info['fs']]
        f.seek(info['off']); d=f.read(info['cs'])
        return zlib.decompress(d) if info['flags']&1 else d

if __name__=='__main__':
    cmd=sys.argv[1]
    if cmd=='ls':
        for p in sys.argv[3:]:
            for name,i in entries(p):
                if fnmatch.fnmatch(name,sys.argv[2]): print(os.path.basename(p),name,i['fs'])
    elif cmd=='x':  # x <rda> <nome> <saida>
        for name,i in entries(sys.argv[2]):
            if name==sys.argv[3]:
                open(sys.argv[4],'wb').write(read(sys.argv[2],i)); print('ok',i['fs'])
