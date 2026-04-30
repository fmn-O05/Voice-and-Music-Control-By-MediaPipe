"""Hand Gesture Control – entry point.

Usage examples
--------------
  python main.py music
  python main.py volume
  python main.py volume --hand left
  python main.py volume --hand right
"""

import argparse
import logging
import sys


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="gesture-control",
        description="Control system volume and media playback with hand gestures.",
    )
    subparsers = parser.add_subparsers(dest="mode", required=True)

    subparsers.add_parser(
        "music",
        help="Media control (play/pause, next, previous) using right-hand pinch gestures.",
    )

    vol = subparsers.add_parser(
        "volume",
        help="System volume control using open / closed hand gesture.",
    )
    vol.add_argument(
        "--hand",
        choices=["left", "right", "both"],
        default="both",
        metavar="HAND",
        help="Which hand to use: left | right | both  (default: both)",
    )

    return parser


def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )

    parser = _build_parser()
    args = parser.parse_args()

    # Import lazily so that missing optional dependencies (e.g. pycaw on Linux)
    # only cause errors when the relevant mode is actually requested.
    if args.mode == "music":
        from gesture_control import music_control
        music_control.run()
    elif args.mode == "volume":
        from gesture_control import volume_control
        volume_control.run(hand=args.hand)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
