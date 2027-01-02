# Grasshopper 2 電池圖鑑 · コンポーネント図鑑 · 컴포넌트 도감

網站／ウェブ版／웹 버전：**https://zionw.github.io/grasshopper2-atlas/**

## 繁體中文

> **本站內容由 AI 生成，可能會有錯誤。使用前請查證官方文件，並在 Rhino 裡實際測試。**

Rhino 9 的 Grasshopper 2 共 1,433 顆電池，每顆都有用途、輸入與輸出說明，並附可操作的小圖例。另有 Grasshopper 1 對照表（754 筆，附兩代電池圖示）、六個用 GH2 重做的 GH1 經典範例。每個專區都有自己的 PDF，見下方表格或[下載頁](https://zionw.github.io/grasshopper2-atlas/#dl)。

其他專區：

- [Grasshopper 1](https://zionw.github.io/grasshopper2-atlas/#g1)：754 顆內建電池，逐顆有說明、輸入輸出與小圖例
- [Kangaroo 2](https://zionw.github.io/grasshopper2-atlas/#k2)：以 GH1 為主，101 顆電池（全部有小圖例）、六個模擬與六張 GH1 接線圖
- [Karamba3D](https://zionw.github.io/grasshopper2-atlas/#ka)：以 GH1 為主，依 Windows 版 Rhino 9 上的 Karamba 3.3.26356 實機整理 104 顆電池的輸入輸出，全部有小圖例與實機外觀圖；附四個實機範例（簡支梁、桁架、門形框架、板殼）與網頁平面剛架計算的比對；另有附 45 張圖說的結構力學與操作對照（支承、斷面、接合、載重、分析種類、判讀與排錯），數值同樣用 3.3 實測並和公式比較
- [VisualARQ 3](https://zionw.github.io/grasshopper2-atlas/#va)：只有 Windows 版。依 Windows 版 Rhino 9 上的 VisualARQ 3.12 SR2 實機整理 304 顆電池的輸入輸出與實機外觀圖，全部有小圖例；附三個實機範例（牆與樓板、柱與梁、樓梯與欄杆）與手算比對；另有在 Rhino 裡的功能說明（操作順序、指令對照、與一般 Rhino 指令的關係）與實機小屋圖片
- [常用外掛](https://zionw.github.io/grasshopper2-atlas/#pl)：23 個外掛的用途與平台，其中九個有逐顆說明：[Ladybug](https://zionw.github.io/grasshopper2-atlas/#lb)、[Honeybee](https://zionw.github.io/grasshopper2-atlas/#hb)、[Dendro](https://zionw.github.io/grasshopper2-atlas/#de)、[Cocoon](https://zionw.github.io/grasshopper2-atlas/#co)、[Human](https://zionw.github.io/grasshopper2-atlas/#hu)、[EleFront](https://zionw.github.io/grasshopper2-atlas/#ef)、[Anemone](https://zionw.github.io/grasshopper2-atlas/#an)、[Bifocals](https://zionw.github.io/grasshopper2-atlas/#bi)、[VisualARQ 3](https://zionw.github.io/grasshopper2-atlas/#va)（只有 Windows 版）。九個外掛共 867 顆，全部有小圖例
- [Rhino 9](https://zionw.github.io/grasshopper2-atlas/#r9)：系統需求與新功能
- [介面](https://zionw.github.io/grasshopper2-atlas/#ui)：Grasshopper 1 與 2 的介面差別、安裝外掛的方法與常用調整

注意事項：

- 非官方資料。名稱與說明自行撰寫，日文與韓文名稱由詞彙表組合而成，未經母語者校對，歡迎開 issue 指正。
- 圖例是網頁裡重寫的簡化示範，數值以軟體實際運算為準。功能相近的電池會共用同一張圖例，GH1 有部分電池沿用 GH2 的圖例。
- 對照表的「官方對應」依 GH2 內建轉換規則，「本站建議」為人工比對。
- 電池外觀大圖直接連到 McNeel 官方文件。`img/ic1.webp`（GH1）、`img/ic2.webp`（GH2）與 `img/ic3.webp`（Kangaroo 2）是供辨識用的電池圖示。圖示、外觀圖與軟體介面的著作權都屬 Robert McNeel & Associates，不隨本倉庫授權。
- Kangaroo 2 由 Daniel Piker 開發，隨 Rhino 提供，圖示著作權屬原作者與 Robert McNeel & Associates。網頁上的模擬是另外寫的簡化版，不是 Kangaroo 的程式碼。
- Karamba3D 由 Clemens Preisinger 與 Karamba3D 團隊開發，本站與該團隊無關。網頁示範是自行撰寫的一階線性計算，不是 Karamba 的結果，不能用於實際結構設計。實機範例用 Karamba 3.3 試用版計算（限 20 根樑、50 片板殼），接線圖顯示電池圖示並標上名稱，圖示著作權屬 Karamba3D 團隊與 Robert McNeel & Associates；清單裡的電池外觀圖關掉圖示，只顯示名稱。
- GH1 電池的輸入與輸出由 AI 依既有知識整理，沒有逐顆核對。
- 外掛說明依各外掛的公開文件自行撰寫，沒有收錄外掛的程式碼、圖示或原文，小圖例也不是外掛的計算結果。Ladybug Tools、Dendro（ryein、ECR Labs）、Cocoon（David Stasiuk）、Human（Andrew Heumann）、EleFront（Front Inc.、VIA）、Anemone（Mateusz Zwierzycki）、Bifocals（Marc Syp、NBBJ）與 VisualARQ（Asuni CAD）的權利屬各自作者，本站與他們無關。
- VisualARQ 3 的電池清單與範例在 Windows 版 Rhino 9 的 VisualARQ 3.12 SR2 實機確認。門窗在 Grasshopper 裡沒有開洞、Roof 沒有產生幾何、柱的 VisualARQ Volume 多乘一次柱高，這些測試時發現的問題都寫在專區裡。
- 參考資料：[Grasshopper 2 文件](https://www.rhino3d.com/docs/grasshopper2/index.html)（Rhino 9.4，2026-12-31 版）。

## PDF

| 專區 | 中文 | 日本語 | 한국어 |
|---|---|---|---|
| 電池圖鑑（GH2） | [PDF](pdf/gh2-atlas-g2-zh.pdf) | [PDF](pdf/gh2-atlas-g2-ja.pdf) | [PDF](pdf/gh2-atlas-g2-ko.pdf) |
| 新舊對照 | [PDF](pdf/gh2-atlas-gh1-zh.pdf) | [PDF](pdf/gh2-atlas-gh1-ja.pdf) | [PDF](pdf/gh2-atlas-gh1-ko.pdf) |
| 經典範例 | [PDF](pdf/gh2-atlas-ex-zh.pdf) | [PDF](pdf/gh2-atlas-ex-ja.pdf) | [PDF](pdf/gh2-atlas-ex-ko.pdf) |
| Grasshopper 1 | [PDF](pdf/gh2-atlas-g1-zh.pdf) | [PDF](pdf/gh2-atlas-g1-ja.pdf) | [PDF](pdf/gh2-atlas-g1-ko.pdf) |
| Kangaroo 2 | [PDF](pdf/gh2-atlas-k2-zh.pdf) | [PDF](pdf/gh2-atlas-k2-ja.pdf) | [PDF](pdf/gh2-atlas-k2-ko.pdf) |
| Karamba3D | [PDF](pdf/gh2-atlas-ka-zh.pdf) | [PDF](pdf/gh2-atlas-ka-ja.pdf) | [PDF](pdf/gh2-atlas-ka-ko.pdf) |
| 常用外掛總覽 | [PDF](pdf/gh2-atlas-pl-zh.pdf) | [PDF](pdf/gh2-atlas-pl-ja.pdf) | [PDF](pdf/gh2-atlas-pl-ko.pdf) |
| Ladybug | [PDF](pdf/gh2-atlas-lb-zh.pdf) | [PDF](pdf/gh2-atlas-lb-ja.pdf) | [PDF](pdf/gh2-atlas-lb-ko.pdf) |
| Honeybee | [PDF](pdf/gh2-atlas-hb-zh.pdf) | [PDF](pdf/gh2-atlas-hb-ja.pdf) | [PDF](pdf/gh2-atlas-hb-ko.pdf) |
| Dendro | [PDF](pdf/gh2-atlas-de-zh.pdf) | [PDF](pdf/gh2-atlas-de-ja.pdf) | [PDF](pdf/gh2-atlas-de-ko.pdf) |
| Cocoon | [PDF](pdf/gh2-atlas-co-zh.pdf) | [PDF](pdf/gh2-atlas-co-ja.pdf) | [PDF](pdf/gh2-atlas-co-ko.pdf) |
| Human | [PDF](pdf/gh2-atlas-hu-zh.pdf) | [PDF](pdf/gh2-atlas-hu-ja.pdf) | [PDF](pdf/gh2-atlas-hu-ko.pdf) |
| EleFront | [PDF](pdf/gh2-atlas-ef-zh.pdf) | [PDF](pdf/gh2-atlas-ef-ja.pdf) | [PDF](pdf/gh2-atlas-ef-ko.pdf) |
| Anemone | [PDF](pdf/gh2-atlas-an-zh.pdf) | [PDF](pdf/gh2-atlas-an-ja.pdf) | [PDF](pdf/gh2-atlas-an-ko.pdf) |
| Bifocals | [PDF](pdf/gh2-atlas-bi-zh.pdf) | [PDF](pdf/gh2-atlas-bi-ja.pdf) | [PDF](pdf/gh2-atlas-bi-ko.pdf) |
| VisualARQ 3 | [PDF](pdf/gh2-atlas-va-zh.pdf) | [PDF](pdf/gh2-atlas-va-ja.pdf) | [PDF](pdf/gh2-atlas-va-ko.pdf) |
| Rhino 9 | [PDF](pdf/gh2-atlas-r9-zh.pdf) | [PDF](pdf/gh2-atlas-r9-ja.pdf) | [PDF](pdf/gh2-atlas-r9-ko.pdf) |
| 介面 | [PDF](pdf/gh2-atlas-ui-zh.pdf) | [PDF](pdf/gh2-atlas-ui-ja.pdf) | [PDF](pdf/gh2-atlas-ui-ko.pdf) |
| 全部合成一本 | [PDF](grasshopper2-atlas-zh.pdf) | [PDF](grasshopper2-atlas-ja.pdf) | [PDF](grasshopper2-atlas-ko.pdf) |

## 日本語

> **内容はAIが生成したもので、誤りを含む可能性があります。使う前に公式資料を確認し、Rhinoで実際に試してください。**

Rhino 9 の Grasshopper 2 の全1,433コンポーネントを、用途・入出力・図解つきで説明する非公式の図鑑です。GH1 対応表、6つの作例、Grasshopper 1・Kangaroo 2・Karamba3D・Ladybug・Honeybee・VisualARQ 3 などのプラグイン・Rhino 9 の特集を含み、PDF は章ごとにダウンロードできます。Karamba3D は Windows 版 Rhino 9 と Karamba 3.3 の実機で、全104コンポーネントの入出力と4つの計算例を確かめました。VisualARQ 3 も同じく実機で304コンポーネントと3つの例を確認し、Grasshopper 1 と 2 の画面の違いをまとめた「画面」の章を加えました。日本語は機械的に組み立てた訳を含み、ネイティブの校正は受けていません。誤りは issue でお知らせください。

## 한국어

> **내용은 AI가 생성했으며 오류가 있을 수 있습니다. 사용하기 전에 공식 문서를 확인하고 Rhino에서 직접 시험하세요.**

Rhino 9의 Grasshopper 2 컴포넌트 1,433개를 용도, 입출력, 그림과 함께 설명하는 비공식 도감입니다. GH1 대응표, 예제 여섯 개, Grasshopper 1·Kangaroo 2·Karamba3D·Ladybug·Honeybee·VisualARQ 3 등의 플러그인·Rhino 9 특집을 포함하며 PDF는 구역별로 받을 수 있습니다. Karamba3D는 Windows판 Rhino 9와 Karamba 3.3 실기에서 컴포넌트 104개의 입출력과 계산 예제 네 개를 확인했습니다. VisualARQ 3도 실기에서 컴포넌트 304개와 예제 세 개를 확인했고, Grasshopper 1과 2의 화면 차이를 정리한 '화면' 장을 더했습니다. 한국어는 기계적으로 조합한 번역을 포함하며 원어민 교정을 거치지 않았습니다. 오류는 issue로 알려 주세요.

## Build

```
python3 src/build.py . --web
python3 -m http.server 8000
node src/pdf.mjs http://localhost:8000/ . https://zionw.github.io/grasshopper2-atlas/
```

Windows: set `PYTHONUTF8=1` before running `build.py`. `pdf.mjs` looks for Chrome, then Edge; set `CHROME` to use another browser.
