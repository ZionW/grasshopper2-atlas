import json,os,sys
S=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];os.makedirs(O,exist_ok=True)
d=json.load(open(S+'/data.json'));zn=json.load(open(S+'/zh/names.json'));zn.update({'Second ':'第二','Motion':'移動量','Paper Type':'紙張類型','Tree ':'樹木','Base ':'底部圓'})
zh={}
for i in range(7):
  for l in open(f'{S}/zh/{i:02}.txt'):
    if l.strip(): a=l.rstrip('\n').split('|',2);zh[int(a[0])]=a[1:]
T=dict(item='單項',list='清單',tree='資料樹',required='必填',optional='選填',number='數字',integer='整數',point3='三維點',boolean='布林值',plane='平面',mesh='網格',field='場',text='文字',angle='角度',vector='向量',line='直線',interval='區間',function='函數',transformation='變換',rectangle='矩形',numeric='數值',circle='圓',polyline='聚合線',colour='顏色',box='方塊',graph='圖（網絡）',sphere='球',gradient='漸層',region='區域',arc='圓弧',random='亂數產生器',tube='管',triangle='三角形',deformation='變形',tuple='元組',view='視圖',duration='時間長度',date='日期',point2='二維點',textdot='文字點',cage='變形框',identifier='識別碼')
T.update({'curve locus':'曲線位置','C-distribution':'連續分布','D-distribution':'離散分布','meta data':'中繼資料','surface locus':'曲面位置','complex number':'複數','tree path':'資料樹路徑','may be null':'可為空值','mesh facet':'網格面','meta name':'中繼資料名稱','point-N':'N 維點'})
N,F={},{}
ix=lambda m,k:m.setdefault(k,len(m))
D=[]
import re
for i,x in enumerate(d):
  # Second 在時間電池是「秒」，在 Combine Deform 是「第二」，用尾端空格分開
  if x['n']=='Combine Deform': x['p']=[[a,'Second ' if n=='Second' else n,*r] for a,n,*r in x['p']]
  P=[[int(a=='output'),ix(N,n),ix(F,'、'.join(T[t.strip()] for t in f.split(' · ')))] for a,n,f,_ in x['p']]
  D.append([x['i'],x['n'],zh[i][0],zh[i][1],x['c'],x['s'],P,int(bool(x['ex']))])
CAT={'Params':['參數'],'Maths':['數學'],'Data':['資料'],'Text':['文字'],'Vector':['向量'],'Curve':['曲線'],'Surface':['曲面'],'Mesh':['網格'],'Intersect':['相交'],'Transform':['變換'],'Display':['顯示']}
SUB=dict(Analysis='分析',Conic='圓錐曲線',Fragment='片段',Freeform='自由造形',Line='直線',Polygon='多邊形',Filter='過濾',List='清單',Meta='中繼資料',Metric='檢查與量測',Order='排序',Sets='集合',Tree='資料樹',Colour='顏色',Gradient='漸層',Scene='場景',Time='時間',View='視圖',Visuals='視覺標示',Intersection='交集',Operators='運算',Region='區域',Relation='關係',Complex='複數',Function='函數',Operator='運算子',Random='亂數',Script='腳本',Seq='數列',Special='特殊函數',Statistics='統計',Trig='三角函數',Graph='圖（網絡）',Modifiers='編修',Polytope='多面體',Topology='拓撲',Data='資料',Geometric='幾何',Input='輸入',Numeric='數值',Util='工具',Modifier='編修',Primitive='基本形體',SubD='細分曲面',Create='建立',Encoding='編碼',Affine='仿射',Exotic='特殊變形',IJK='四元數',Rigid='剛體',Field='場',Interval='區間',Plane='平面',Point='點',Spread='分布',Vector='向量')
assert not {x['s'] for x in d}-set(SUB),{x['s'] for x in d}-set(SUB)
st=next(x['i'] for x in d if x['n']=='Array Along Curve')
j=lambda v:json.dumps(v,ensure_ascii=False,separators=(',',':'))
sys.path.insert(0,S+'/jk');import names
TJ=[dict(item=a,list=b,tree=c) for a,b,c in(('単一','リスト','ツリー'),('단일','리스트','트리'))]
TW='required optional number integer point3 boolean plane mesh field text angle vector line interval function transformation rectangle numeric circle polyline colour box graph sphere gradient region arc random tube triangle deformation tuple view duration date point2 textdot cage identifier'.split()
TJ[0].update(zip(TW,'必須 任意 数値 整数 3次元点 真偽値 平面 メッシュ 場 テキスト 角度 ベクトル 直線 区間 関数 変換 長方形 数値型 円 ポリライン 色 ボックス グラフ 球 グラデーション 領域 円弧 乱数生成器 チューブ 三角形 変形 タプル ビュー 時間の長さ 日付 2次元点 テキストドット ケージ 識別子'.split()))
TJ[1].update(zip(TW,'필수 선택 숫자 정수 3차원점 불리언 평면 메시 필드 텍스트 각도 벡터 선 구간 함수 변환 직사각형 수치 원 폴리라인 색상 박스 그래프 구 그라데이션 영역 호 난수생성기 튜브 삼각형 변형 튜플 뷰 시간길이 날짜 2차원점 텍스트도트 케이지 식별자'.split()))
TK=['curve locus','C-distribution','D-distribution','meta data','surface locus','complex number','tree path','may be null','mesh facet','meta name','point-N']
TJ[0].update(zip(TK,['曲線位置','連続分布','離散分布','メタデータ','サーフェス位置','複素数','ツリーパス','null可','メッシュファセット','メタ名','N次元点']));TJ[1].update(zip(TK,['곡선 위치','연속 분포','이산 분포','메타 데이터','서피스 위치','복소수','트리 경로','null 가능','메시 패싯','메타 이름','N차원 점']))
assert not set(T)-set(TJ[0]) and not set(T)-set(TJ[1]),set(T)-set(TJ[0])
iT={v:k for k,v in T.items()}
CJ=[['パラメータ','数学','データ','テキスト','ベクトル','曲線','サーフェス','メッシュ','交差','変形','表示'],['파라미터','수학','데이터','텍스트','벡터','곡선','서피스','메시','교차','변형','표시']]
SJ=[dict(zip(SUB,a.split())) for a in('分析 円錐曲線 断片 自由形状 直線 多角形 フィルタ リスト メタデータ 検査と計測 順序 集合 データツリー 色 グラデーション シーン 時間 ビュー 視覚表示 交差 演算 領域 関係 複素数 関数 演算子 乱数 スクリプト 数列 特殊関数 統計 三角関数 グラフ 編集 多面体 トポロジー データ ジオメトリ 入力 数値 ユーティリティ 編集 プリミティブ SubD 作成 符号化 アフィン 特殊変形 四元数 剛体 場 区間 平面 点 分布 ベクトル','분석 원뿔곡선 조각 자유형상 선 다각형 필터 리스트 메타데이터 검사와측정 순서 집합 데이터트리 색상 그라데이션 장면 시간 뷰 시각표시 교차 연산 영역 관계 복소수 함수 연산자 난수 스크립트 수열 특수함수 통계 삼각함수 그래프 편집 다면체 토폴로지 데이터 지오메트리 입력 수치 유틸리티 편집 기본형상 SubD 만들기 인코딩 아핀 특수변형 사원수 강체 필드 구간 평면 점 분포 벡터')]
jk={}
for i in range(3):
  for l in open(f'{S}/jk/d{i}.txt'):
    if l.strip(): a=l.rstrip('\n').split('|');jk[int(a[0])]=a[1:3]
LX=[dict(n=[x[2] for x in D],d=[x[3] for x in D],p=[zn.get(k,k) for k in N],f=list(F),c=[v[0] for v in CAT.values()],s=list(SUB.values()))]
for L in 0,1:
  sep='、' if L==0 else ', '
  LX.append(dict(n=[names.name(x['n'],L) for x in d],d=[jk[i][L] for i in range(len(d))],p=[['秒','초'][L] if k=='Second' else names.name(k if k in names.OV else k.strip(),L) for k in N],f=[sep.join(TJ[L][iT[t]] for t in f.split('、')) for f in F],c=CJ[L],s=list(SJ[L].values())))
assert all(len(s)==len(SUB) for s in SJ)
UI=dict((a,[b,c]) for a,b,c in(l.rstrip('\n').split('|') for l in open(S+'/jk/ui.txt') if l.strip()));RUN=json.load(open(S+'/jk/runs.json'));GH1=json.load(open(S+'/cmp.json'))['rows']
G1X={int(l.split('|',1)[0]):l.rstrip('\n').split('|')[1:] for l in open(S+'/jk/g1.txt') if l.strip()};KA,R9=[[[*r[:2],r[2] if f=='r9' else int(r[2]),r[3:]] for r in (l.rstrip('\n').split('|') for l in open(f'{S}/jk/{f}.txt') if l.strip())] for f in('ka','r9')];PL=json.load(open(S+'/jk/pl.json'))
assert not [i for i,r in enumerate(GH1) if not r[4] and i not in G1X]
# kaio.json：Karamba 3.1.60921 在 Rhino 9 實機讀出的輸入輸出與下拉選單模式
KAIO=json.load(open(S+'/jk/kaio.json'));assert {r[1] for r in KA}==set(KAIO),{r[1] for r in KA}^set(KAIO)
K2=json.load(open(S+'/jk/k2.json'));KT=[l.rstrip('\n').split('|') for l in open(S+'/jk/k2.txt') if l.strip()];assert len(K2)==len(KT)
BK=json.load(open(S+'/jk/bk/bk.json'));P3=lambda f:{r[0]:r[1:] for r in (l.rstrip('\n').split('|') for l in open(f'{S}/jk/bk/{f}.txt') if l.strip())};PAR,BC=P3('par'),P3('cat')
assert all(len(v)==3 for v in [*PAR.values(),*BC.values()]),[k for k,v in [*PAR.items(),*BC.items()] if len(v)!=3]
# g1io.txt 依 cmp.json 的分類順序一顆一段，? 代表尚未收錄
GIO={};GS={}
for i,r in enumerate(GH1): GS.setdefault(r[2]+'>'+r[3],[]).append(i)
for l in open(S+'/jk/g1io.txt'):
  g,v=l.rstrip('\n').split(': ',1);v=re.sub(r'\{(\d);x\}',r'{\1,x}',v) if 'Entwine' not in v else v;A=[a.strip() for a in re.sub(r'\{(\d);x\}',r'{\1}',v).split(';')]
  assert len(A)==len(GS[g]),(g,len(A),len(GS[g]));GIO.update({i:a for i,a in zip(GS[g],A) if a!='?'})
st=0
D=[[x[0],x[1],'','',*x[4:]] for x in D]
data=('const CAT='+j({k:[''] for k in CAT})+',SUB='+j({k:'' for k in SUB})+',NAMES='+j([[k,''] for k in N])+',FACT='+j(['']*len(F))+',UI='+j(UI)+',RUN='+j(RUN)+',GH1='+j(GH1)+',G1X='+j(G1X)+',KA='+j(KA)+',KAIO='+j(KAIO)+',R9='+j(R9)+',PL='+j(PL)+',K2='+j(K2)+',K2X='+j([[r[a:a+2] for r in KT] for a in(1,3,5)])+',BR='+j(BK)+',PDF='+j(json.load(open(S+'/jk/pdf.json')))+',PAR='+j(PAR)+',BC='+j(BC)+',GIO='+j(GIO)+',\nLX=[\n'+',\n'.join(map(j,LX))+'],\nDATA=[\n'+',\n'.join(map(j,D))+'\n];\n')
R=lambda f:open(f'{S}/site/{f}').read()
# engine.js 整份包在 { } 裡；k2.js 要用到它的函式，所以放進同一個區塊
eng=R('engine.js');assert eng[:2]=='{\n'
app='\n'.join([*map(R,['i18n.js','demo1.js','demo2.js','demo3.js','demo4.js','pages.js']),'{\n'+R('k2.js')+R('more.js')+R('book.js')+R('bdemo.js')+R('bdemo2.js')+R('bdemo3.js')+eng[2:]])
# 檢查：介面用到的中文都有日韓文
pg=open(S+'/site/page.html').read();need=set(re.findall(r"U\('([^']+)'",app))|set(re.findall(r'data-u[^>]*>(.*?)</(?:h1|a|span|button|p)>',pg))
ex=open(S+'/site/pages.js').read();i=ex.index('EX=[');need|={t for t in re.findall(r"'([^']*)'",ex[i:]) if re.search('[一-龥]',t) and not re.match('.+ [XY]$|[XYZ] 比例',t)}|set(re.findall(r"[{,]([一-龥]+):\[",ex))
k=open(S+'/site/k2.js').read();need|={t for t in re.findall(r"'([^'\n]*)'",k) if re.search('^[^`$<>]*[一-龥]',t) and '`' not in t}|set(re.findall(r"[{,]([一-龥]+):[\[f]",k))
k=open(S+'/site/more.js').read();need|={t for t in re.findall(r"'([^'\n]*)'",k) if re.search('[一-龥]',t) and not re.search('[`$<>]',t)}|{r[0] for r in KA+R9+PL if re.search('[一-龥]',r[0])}
k=open(S+'/site/book.js').read()+open(S+'/site/bdemo.js').read()+open(S+'/site/bdemo2.js').read()+open(S+'/site/bdemo3.js').read();need|=set(re.findall(r"[{,]([一-龥]+):[\[tf]",k))|{t for t in re.findall(r"'([^'\n]*)'",k) if re.search('[一-龥]',t) and not re.search('[`$<>]|一-龥',t)}
need|=set(re.findall(r"U\('([^']+)'",open(S+'/site/print.js').read()))
print('\n'.join(sorted(need-set(UI)-set(RUN))))
assert not need-set(UI)-set(RUN),need-set(UI)-set(RUN)
assert '</script' not in data+app
import base64,shutil
web='--web' in sys.argv;im,wh=json.load(open(S+'/caps.json'));assert len(wh)==len(D) and (web or im)
E=sorted(os.listdir(S+'/site/img'));
if web: shutil.copytree(S+'/site/img',O+'/img',dirs_exist_ok=True)
data+='const WH='+j(wh)+',EI='+j({f.rsplit('.',1)[0]:'img/'+f if web else 'data:image/'+f.rsplit('.',1)[1]+';base64,'+base64.b64encode(open(S+'/site/img/'+f,'rb').read()).decode() for f in E})+(';\n' if web else ',IMG='+j(im)+';\n')
# 外掛電池的實機外觀圖（cimg/ka_000.webp…）：網頁版才放，單檔版不放
def wdim(f):
  b=open(f,'rb').read(30);t=b[12:16]
  if t==b'VP8X':return[1+int.from_bytes(b[24:27],'little'),1+int.from_bytes(b[27:30],'little')]
  if t==b'VP8L':v=int.from_bytes(b[21:25],'little');return[1+(v&16383),1+(v>>14&16383)]
  return[int.from_bytes(b[26:28],'little')&16383,int.from_bytes(b[28:30],'little')&16383]
CI={}
if web:
  for f in sorted(os.listdir(S+'/site/cimg')):CI.setdefault(f[:2],[]).append(wdim(S+'/site/cimg/'+f))
  shutil.copytree(S+'/site/cimg',O+'/cimg',dirs_exist_ok=True)
assert not CI or (len(CI['ka'])==len(KA) and len(CI['va'])==len(BK['r']['va']))
data+='const CI='+j(CI)+';\n'
h=pg.replace('<script src="data.js"></script><script src="app.js"></script>','<script>\n'+data+'</script>\n<script>\n'+app+'\n</script>')
open(O+'/index.html','w').write(h)
if __name__=='__main__': print(len(h))
