# Text Find & Replace (recursive)
# Usage: python py_text_find_replace.py ROOT 'find' 'replace' [--ext .txt,.md]
import sys, os, fnmatch

def iter_files(root, exts):
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            if not exts or any(fnmatch.fnmatch(name, f"*{e}") for e in exts):
                yield os.path.join(dirpath, name)

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python py_text_find_replace.py ROOT 'find' 'replace' [--ext .txt,.md]"); raise SystemExit(1)
    root, src, dst = sys.argv[1:4]
    exts = []
    if "--ext" in sys.argv:
        i = sys.argv.index("--ext")
        if i+1 < len(sys.argv): exts = [e.strip() for e in sys.argv[i+1].split(",") if e.strip()]
    nfiles = 0; nchanges = 0
    for path in iter_files(root, exts):
        try:
            with open(path, encoding="utf-8") as f: content = f.read()
            if src in content:
                nfiles += 1
                content2 = content.replace(src, dst)
                nchanges += content.count(src)
                with open(path, "w", encoding="utf-8") as f: f.write(content2)
        except Exception:
            pass
    print(f"Changed {nchanges} occurrence(s) across {nfiles} file(s).")
