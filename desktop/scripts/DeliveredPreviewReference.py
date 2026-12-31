#!/usr/bin/env python3
# Independent 160x100 top-left RGBA oracle; no library or capture.
import hashlib,json
W,H=160,100
colors=['ff0000ff','00ff00ff','0000ffff','ffff00ff','00ffffff','ff00ffff']
def image(cue):
 b=bytearray(bytes.fromhex('171a20ff')*(W*H))
 def rect(x,y,w,h,c):
  v=bytes.fromhex(c); assert len(v)==4
  for yy in range(y,y+h):
   for xx in range(x,x+w): b[(yy*W+xx)*4:(yy*W+xx)*4+4]=v
 for x in (8,57,106):rect(x,8,46,12,'242833ff')
 rect(8,24,144,44,'2d333eff');rect(140,27,8,8,'f04444ff')
 for i,c in enumerate(colors):rect(47+(i%3)*18,28+(i//3)*18,18,18,c)
 if cue:rect(47,28,3,1,'ffffffff');rect(47,28,1,3,'ffffffff')
 for x,w,c in [(8,32,'242833ff'),(44,32,'242833ff'),(80,32,'2869baff'),(116,36,'242833ff')]:rect(x,72,w,10,c)
 rect(8,86,70,10,'2869baff');rect(82,86,70,10,'4c5668ff')
 return bytes(b)
if __name__=='__main__':print(json.dumps({str(cue):hashlib.sha256(image(cue)).hexdigest() for cue in (False,True)},sort_keys=True))
