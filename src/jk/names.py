import json,re,os
S=os.path.dirname(os.path.abspath(__file__));W=json.load(open(S+'/W.json'))
try: OV=json.load(open(S+'/ov.json'))
except Exception: OV={}
PJ=dict(zip('from to in between on by at and with for of towards per into'.split(),[('から',''),('へ',''),('内',''),('間',''),('上',''),('で',''),('で',''),('と',''),('付き',''),('用',''),('の',''),('の方へ',''),('あたり',''),('へ','')]))
PK=dict(zip('from to in between on by at and with for of towards per into'.split(),['에서','까지','안','사이','위','기준','위치','및','포함','용','의','쪽으로','당','으로']))
def w(t,l):
  k=t.lower()
  if k in W and W[k][l]: return W[k][l]
  if '-' in t and len(t)>2 and not re.fullmatch(r'[A-Z]-[A-Z]',t):
    P=t.split('-')
    if all(p.lower() in W for p in P): return ('・' if l==0 else '-').join(W[p.lower()][l] for p in P)
  if '/' in t and len(t)>1: return '/'.join(w(p,l) for p in t.split('/'))
  if '·' in t: return '·'.join(w(p,l) for p in t.split('·'))
  return t
def phr(ts,l):
  o=''
  for t in ts:
    x=w(t,l)
    if not x: continue
    o+= (' ' if o and (l==1 or (re.match(r'[A-Za-z0-9]',x) and re.search(r'[A-Za-z0-9]$',o))) else '')+x
  return o
V=set('Pick Shatter Break Resample Connect Decode Encode Harvest Siphon Pare Peek Renumber Resolve Widen Recentre Dissolve Evaluate Dissect Explode Decompose Modify Change Combine Offset Make Crop Tilt Trim Split Transfer Unflatten Flatten Remap Adjust Construct Subdivide Align Cull Find Join Blur Clothe Collapse Delete Fill Flip Match Merge Move Pull Rebuild Set Smooth Unify Unweld Warp Weld Reduce Retopologise Read Divide Grow Extrude Blend Cap Chamfer Ease Fillet Fit Inflate Patch Refit Reverse Untrim Concatenate Parse Decrypt Deserialise Encrypt Serialise Normalise Remove Replace Scale Classify Extract Apply Invert Unitise Array Rotate Repeat Orient Biject Limit Sort Stack Flick Cycle Decimate Project Push Populate Resize Edit Expand Shoot Truncate Interpolate Round Compose Reparametrise Cross Sift Shift Reverse Simplify Graft Prune Rename Duplicate Insert Repeat Weave Dispatch Partition Replace Sub Clean Compact Filter Assign Remove Strip Create Delete Inspect Swap Shuffle Punch Snip Fragment Bracket Jitter Random·x Convert Close Open Extend Rebuild Seam Trim Bend Untangle Tween'.split())
OJ={'Resolve':('判別','판별'),'Pick':('選択','선택'),'Break':('切断','끊기'),'Renumber':('番号振り直し','번호 재지정'),'Widen':('幅付け','폭 부여'),'Recentre':('中心移動','중심 이동'),'Dissolve':('解除','해체'),'Set':('設定','설정'),'Find':('検索','찾기'),'Fill':('充填','채우기'),'Match':('一致','맞추기'),'Smooth':('平滑化','매끄럽게'),'Ease':('なだらか化','완만화'),'Round':('丸め','반올림'),'Limit':('制限','제한'),'Modify':('変更','수정'),'Make':('作成','만들기'),'Colour':('着色','색칠')}
def bat(s):
  c=ord(s[-1]) if s else 0
  return 0xAC00<=c<=0xD7A3 and (c-0xAC00)%28 not in(0,8)
def name(n,l):
  if n in OV and OV[n][l]: return OV[n][l]
  m=re.fullmatch(r'(.*)\((.*)\)(.*)',n)
  if m: return name(m[1].strip(),l)+('（%s）' if l==0 else '(%s)')%name(m[2],l)+m[3]
  t=n.split()
  q=re.fullmatch(r'(.+?) ([23N5]) (Points|Planes|Lines|Tangents|Spheres)',n)
  if q: return f'{name(q[1],l)}（{q[2]}{w(q[3],l)}）' if l==0 else f'{name(q[1],l)}({q[2]}{w(q[3],l)})'
  if len(t)>2 and t[0] in V|{'Graft','Cull','Divide','Sort','Fillet'} and t[1].lower()=='by':
    o=name(' '.join(t[2:]),l); v=w(t[0],l); return o+'で'+v if l==0 else o+('으로 ' if bat(o) else '로 ')+v
  if len(t)>1 and t[0] in V and t[-1]!='State':
    v=OJ[t[0]][l] if t[0] in OJ else w(t[0],l); r=t[1:]; k=r[0].lower()
    if k=='along' and len(r)>1: o=phr(r[1:],l); return o+('に沿って' if l==0 else '을 따라 ' if bat(o) else '를 따라 ')+v
    if 'with' in [x.lower() for x in r[:2]] and len(r)>1:
      i=[x.lower() for x in r].index('with'); o=name(' '.join(r[i+1:]),l); h=phr(r[:i],l)
      return (h+'を' if h else '')+o+'で'+v if l==0 else (h+' ' if h else '')+o+('으로 ' if bat(o) else '로 ')+v
    if not any(x.lower() in PK for x in r): return phr(r,l)+('の' if l==0 else ' ')+v
  for i,x in enumerate(t):
    k=x.lower()
    if k in PK and 0<i<len(t)-1:
      a,b=phr(t[:i],l),name(' '.join(t[i+1:]),l)
      if k=='of': return b+('の' if l==0 else ' ')+a
      if k=='to' and not t[0] in V: return a+' → '+b
      if k=='and': return a+('と' if l==0 else ' 및 ')+b
      if k=='with': return (b+'付き'+a) if l==0 else f'{a}({b} 포함)'
      if k=='for': return (b+'用'+a) if l==0 else f'{b}용 {a}'
      return f'{a}（{b}{PJ[k][0]}）' if l==0 else f'{a}({b}{"" if k=="to" or k=="from" else " "}{PK[k]})'
  return phr(t,l)
if __name__=='__main__':
  d=json.load(open(S+'/../data.json'))
  for i,x in enumerate(d): print(i,x['n'],'|',name(x['n'],0),'|',name(x['n'],1))
