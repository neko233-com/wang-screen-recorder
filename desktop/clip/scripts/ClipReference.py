#!/usr/bin/env python3
import hashlib,struct,sys
u=lambda *v:struct.pack('<'+'I'*len(v),*v)
def chunk(tag,b):return tag+u(len(b))+b
def make():
 # bottom-up BGR24, 2-byte row padding, six literal RGB color pairs.
 payloads=[bytes.fromhex('ff000000ffff00000000ff00ff000000'),bytes.fromhex('ffffff0000000000ffff00ff00ff0000')]
 avih=u(100000,400,0,16,2,0,1,16,2,2,0,0,0,0)
 strh=b'vidsDIB '+u(0,0,0,1,10,0,2,16,0xffffffff,0)+struct.pack('<hhhh',0,0,2,2)
 strf=u(40,2,2)+struct.pack('<HH',1,24)+u(0,16,0,0,0,0)
 stream=chunk(b'LIST',b'strl'+chunk(b'strh',strh)+chunk(b'strf',strf))
 header=chunk(b'LIST',b'hdrl'+chunk(b'avih',avih)+stream)
 movie=chunk(b'LIST',b'movi'+b''.join(chunk(b'00db',p) for p in payloads))
 idx=chunk(b'idx1',b''.join(b'00db'+u(16,4+i*24,16) for i in range(2)))
 result=chunk(b'RIFF',b'AVI '+header+movie+idx);assert len(result)==312;return result
if __name__=='__main__':
 want=make();print(hashlib.sha256(want).hexdigest())
 for path in sys.argv[1:]:
  raw=open(path,'rb').read();assert raw==want,(path,len(raw),len(want));assert raw[0:4]==b'RIFF' and struct.unpack_from('<I',raw,4)[0]==len(raw)-8;assert raw[220:224]==b'movi' and raw[272:276]==b'idx1'
