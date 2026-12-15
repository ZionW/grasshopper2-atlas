# Grasshopper 2 電池圖鑑 · コンポーネント図鑑 · 컴포넌트 도감

網站／ウェブ版／웹 버전：**https://zionw.github.io/grasshopper2-atlas/**

## 繁體中文

Rhino 9 的 Grasshopper 2 共 1,425 顆電池，每顆都有用途、輸入與輸出說明，其中 1,179 顆附可操作的小圖例。另有 Grasshopper 1 對照表（754 筆，附兩代電池圖示）、六個用 GH2 重做的 GH1 經典範例、[Kangaroo 2 專區](https://zionw.github.io/grasshopper2-atlas/#k2)（101 顆電池說明與六個即時模擬），以及 PDF 全文（[中](grasshopper2-atlas-zh.pdf)、[日](grasshopper2-atlas-ja.pdf)、[韓](grasshopper2-atlas-ko.pdf)）。

- 非官方資料。名稱與說明自行撰寫，日文與韓文名稱由詞彙表組合而成，未經母語者校對，歡迎開 issue 指正。
- 圖例是簡化示範，數值以 Grasshopper 2 實際運算為準。
- 對照表的「官方對應」依 GH2 內建轉換規則，「本站建議」為人工比對。
- 電池外觀大圖直接連到 McNeel 官方文件。`img/ic1.webp`（GH1）、`img/ic2.webp`（GH2）與 `img/ic3.webp`（Kangaroo 2）是供辨識用的電池圖示。圖示、外觀圖與軟體介面的著作權都屬 Robert McNeel & Associates，不隨本倉庫授權。
- Kangaroo 2 由 Daniel Piker 開發，隨 Rhino 提供，圖示著作權屬原作者與 Robert McNeel & Associates。網頁上的模擬是另外寫的簡化版，不是 Kangaroo 的程式碼。
- 參考資料：[Grasshopper 2 文件](https://www.rhino3d.com/docs/grasshopper2/index.html)（Rhino 9.4，2026-12-14 版）。

## 日本語

Rhino 9 の Grasshopper 2 の全1,425コンポーネントを、用途・入出力・図解つきで説明する非公式の図鑑です。GH1 対応表、6つの作例、Kangaroo 2 特集、PDF を含みます。日本語は機械的に組み立てた訳を含み、ネイティブの校正は受けていません。誤りは issue でお知らせください。

## 한국어

Rhino 9의 Grasshopper 2 컴포넌트 1,425개를 용도, 입출력, 그림과 함께 설명하는 비공식 도감입니다. GH1 대응표, 예제 여섯 개, Kangaroo 2 특집, PDF를 포함합니다. 한국어는 기계적으로 조합한 번역을 포함하며 원어민 교정을 거치지 않았습니다. 오류는 issue로 알려 주세요.

## Build

```
python3 src/build.py . --web
python3 -m http.server 8000
node src/pdf.mjs http://localhost:8000/ . https://zionw.github.io/grasshopper2-atlas/
```
