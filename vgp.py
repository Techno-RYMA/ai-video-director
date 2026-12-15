"""Compatibility entry point for existing command lines."""
if __name__ == "__main__":
    from pathlib import Path
    import runpy
    runpy.run_path(str(Path(__file__).with_name("avd.py")), run_name="__main__")
else:
    from avd import ROOT, build
