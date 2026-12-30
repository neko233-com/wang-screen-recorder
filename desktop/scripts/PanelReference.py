#!/usr/bin/env python3
"""Independent fixed integer pixel oracle for synthetic recorder panel.
No Wang packet parsing, no platform capture, no external files or codecs.
"""
import hashlib,json
W,H=160,100
def make(state,cue=True):
 buf=bytearray(bytes.fromhex('171a20ff')*(W*H))
 def rect(x,y,w,h,hexrgb,clip=(0,0,W,H)):
  left,top,right,bottom=clip;rgb=bytes.fromhex(hexrgb+'ff')
  for yy in range(max(y,top),min(y+h,bottom)):
   for xx in range(max(x,left),min(x+w,right)):
    at=(yy*W+xx)*4;buf[at:at+4]=rgb
 edit=state==2
 for x,active in [(8,False),(57,False),(106,True)]:rect(x,8,46,12,'2869ba' if edit and active else '3a4050' if edit else '242833')
 for f in [(8,24,144,44,'2d333e'),(12,28,68,18,'324d66'),(80,28,68,18,'544b65'),(12,46,68,18,'4a6752'),(80,46,68,18,'6e5a43')]:rect(*f)
 if state==3:
  for x in (13,28,43):rect(x,60,10,3,'ffd166')
 if state in (4,8,9):rect(140,27,8,8,'ffd166')
 if state==5:
  rect(140,27,8,8,'f04444')
  if cue:rect(6,24,5,1,'ffffff',(8,24,152,68));rect(8,22,1,5,'ffffff',(8,24,152,68))
 rect(8,72,32,10,'2869ba' if edit else '242833');rect(44,72,32,10,'3a4050' if edit else '242833');rect(80,72,32,10,'2869ba' if state==5 else '242833');rect(116,72,36,10,'242833')
 rect(8,86,70,10,'be3848' if state==2 else '2869ba' if state in (5,8) else '242833');rect(82,86,70,10,'4c5668' if 2<=state<=5 or state in (8,9) else '242833')
 return bytes(buf)
if __name__=='__main__':
 result={str(s):hashlib.sha256(make(s)).hexdigest() for s in (2,3,5,7,8,9)};result['5-no-cue']=hashlib.sha256(make(5,False)).hexdigest();print(json.dumps(result,sort_keys=True))
