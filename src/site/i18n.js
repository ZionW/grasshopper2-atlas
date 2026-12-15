// ---------- 三語切換：所有中文在顯示前才翻譯，鍵值就是中文原文 ----------
let LG=0;
const LS=['zh','ja','ko'],U=(k,...a)=>{let i=0;return(LG?UI[k]?.[LG-1]??RUN[k]?.[LG-1]??(console.warn('未翻譯',k),k):k).replace(/\{\}/g,()=>a[i++])},
zt=s=>!LG||typeof s!=='string'||s[0]==='\u200b'?s:UI[s]?.[LG-1]??s.replace(/[\u4e00-\u9fff]+/g,r=>RUN[r]?.[LG-1]??UI[r]?.[LG-1]??r).replace(/，/g,LG===1?'、':', ').replace(LG===2?/[：（）。]/g:/(?!)/g,c=>({'：':': ','（':' (','）':')','。':'.'})[c]).replace(/　/g,'  ');
