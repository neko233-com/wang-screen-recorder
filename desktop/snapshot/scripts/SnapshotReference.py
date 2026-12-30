#!/usr/bin/env python3
"""Independent PNG structure/zlib/pixel verification of the original synthetic snapshot only."""
import argparse,hashlib,json,pathlib,struct,zlib
EXPECTED=bytes.fromhex('11223300445566ffaabbccddeef01122')
def verify(path):
 data=path.read_bytes();assert data[:8]==b'\x89PNG\r\n\x1a\n';at=8;chunks=[];idat=b''
 while at<len(data):
  assert at+12<=len(data);n=struct.unpack_from('>I',data,at)[0];typ=data[at+4:at+8];assert n<=len(data)-at-12;payload=data[at+8:at+8+n];crc=struct.unpack_from('>I',data,at+8+n)[0];assert zlib.crc32(typ+payload)&0xffffffff==crc;at+=12+n;chunks.append(typ)
  if typ==b'IHDR':assert payload==struct.pack('>IIBBBBB',2,2,8,6,0,0,0)
  elif typ==b'IDAT':idat+=payload
  elif typ==b'IEND':assert not payload and at==len(data);break
  else:raise AssertionError(typ)
 assert chunks[0]==b'IHDR' and chunks[-1]==b'IEND' and all(t==b'IDAT' for t in chunks[1:-1]);raw=zlib.decompress(idat);assert raw==b'\0'+EXPECTED[:8]+b'\0'+EXPECTED[8:];return dict(bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),pixels_sha256=hashlib.sha256(EXPECTED).hexdigest())
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('png',type=pathlib.Path,nargs='+');a=p.parse_args();rows=[verify(x) for x in a.png];assert all(r==rows[0] for r in rows);print(json.dumps(rows[0],sort_keys=True))
