# filepath: J:\myprog\github copilot\Gunlock\gunclock\clock.py
# UTF-8 (BOM辟｡縺・ 縺ｧ菫晏ｭ倥＠縺ｦ縺上□縺輔＞縲よ律譛ｬ隱槭さ繝｡繝ｳ繝医≠繧翫・

import time
from datetime import datetime

def format_time(use_24: bool = False) -> str:
    \"\"\"迴ｾ蝨ｨ譎ょ綾繧偵ヵ繧ｩ繝ｼ繝槭ャ繝医＠縺ｦ霑斐☆\"\"\"
    if use_24:
        return datetime.now().strftime(\"%H:%M:%S\")
    else:
        return datetime.now().strftime(\"%I:%M:%S %p\")

def start_cli(loop: bool = True, use_24: bool = False, interval: float = 1.0):
    \"\"\"CLI 繝｢繝ｼ繝峨〒譎りｨ医ｒ陦ｨ遉ｺ縲・trl-C 縺ｧ邨ゆｺ・・"\"\"
    try:
        if not loop:
            print(format_time(use_24))
            return
        while True:
            print(format_time(use_24), flush=True)
            time.sleep(interval)
    except KeyboardInterrupt:
        print(\"\\nStopped.\")

def start_gui(use_24: bool = False):
    \"\"\"tkinter 繧堤畑縺・◆邁｡譏・GUI 譎りｨ医Ｕkinter 縺檎┌縺代ｌ縺ｰ萓句､悶ｒ謚輔￡繧九・"\"\"
    try:
        import tkinter as tk
    except Exception as e:
        raise RuntimeError(\"tkinter 縺悟茜逕ｨ縺ｧ縺阪∪縺帙ｓ: \" + str(e))

    root = tk.Tk()
    root.title(\"GunClock\")
    label = tk.Label(root, font=(\"Helvetica\", 48), bg=\"black\", fg=\"white\", padx=20, pady=10)
    label.pack(expand=True, fill=\"both\")

    def update():
        label.config(text=format_time(use_24))
        root.after(500, update)

    update()
    root.mainloop()