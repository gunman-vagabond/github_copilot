# 時計プログラム

このワークスペースには複数のバージョンの時計スクリプトが含まれます。

ファイル
- `clock.py` - 日本語コメント付きのGUI/CLI版（注意: 作成環境のエンコーディングによっては直接実行できない場合があります）
- `clock_ascii.py` - ASCIIのみで書かれた簡易版（こちらはテスト済みで直接実行できます）

使い方（PowerShell）

GUIで起動 (tkinterが必要):

```powershell
python .\clock.py
```

非GUIで1回だけ現在時刻を表示（テスト用、ASCII版）:

```powershell
python .\clock_ascii.py --no-gui
```

24時間表示にするには `--24` を追加します。

注意
- 既知の問題: 一部の環境では日本語を含むソースを作成ツール側が非UTF-8で保存し、Pythonが実行時にデコードエラーになることがあります。
- その場合は `clock_ascii.py` を使用するか、エディタで `clock.py` をUTF-8で保存してから実行してください。
