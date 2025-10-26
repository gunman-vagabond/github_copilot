# filepath: J:\myprog\github copilot\Gunclock\run_gunclock.py
import argparse
from gunclock import clock

def main():
    p = argparse.ArgumentParser(description="GunClock - simple clock (GUI/CLI)")
    p.add_argument("--no-gui", action="store_true", help="GUI 繧剃ｽｿ繧上★ CLI 陦ｨ遉ｺ縺ｫ縺吶ｋ")
    p.add_argument("--once", action="store_true", help="1 蝗槭□縺第凾蛻ｻ繧定｡ｨ遉ｺ縺励※邨ゆｺ・)
    p.add_argument("--24", dest="use24", action="store_true", help="24譎る俣陦ｨ遉ｺ縺ｫ縺吶ｋ")
    p.add_argument("--interval", type=float, default=1.0, help="CLI 譖ｴ譁ｰ髢馴囈・育ｧ抵ｼ・)
    args = p.parse_args()

    if args.no_gui:
        clock.start_cli(loop=not args.once, use_24=args.use24, interval=args.interval)
    else:
        try:
            clock.start_gui(use_24=args.use24)
        except RuntimeError as e:
            print("GUI 繧定ｵｷ蜍輔〒縺阪∪縺帙ｓ縲・LI 繝｢繝ｼ繝峨↓繝輔か繝ｼ繝ｫ繝舌ャ繧ｯ縺励∪縺吶・, e)
            clock.start_cli(loop=not args.once, use_24=args.use24, interval=args.interval)

if __name__ == "__main__":
    main()