import os
import sys
import subprocess
import shutil

DIST_DIR = "dist"

def protect(file_path):
    if not os.path.isfile(file_path):
        print("[ERROR] File not found")
        return

    if not file_path.endswith(".py"):
        print("[ERROR] Only .py files supported")
        return

    print("[*] Obfuscating with PyArmor...")

    result = subprocess.run(
        ["pyarmor", "gen", "--mix-str", "--enable-jit", file_path],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("[ERROR] PyArmor failed:\n", result.stderr)
        return

    output_file = os.path.join(DIST_DIR, os.path.basename(file_path))

    if os.path.exists(output_file):
        print(f"\n[🔥 DONE] Protected file created:")
        print(f"👉 {output_file}")
    else:
        print("[ERROR] Output not found")

def clean():
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python protect_py.py yourfile.py")
    else:
        clean()
        protect(sys.argv[1])