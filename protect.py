import os
import subprocess
import sys
import shutil

DIST_DIR = "dist"
ZIP_NAME = "output.zip"

def run_pyarmor(file):
    print("[1/3] Running PyArmor...")

    result = subprocess.run(
        ["pyarmor", "gen", "--mix-str", "--enable-jit", file],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("[ERROR] PyArmor failed:\n", result.stderr)
        sys.exit(1)

    print("[✓] Obfuscation done")

def zip_output():
    print("[2/3] Zipping output...")

    if os.path.exists(ZIP_NAME):
        os.remove(ZIP_NAME)

    subprocess.run(["zip", "-r", ZIP_NAME, DIST_DIR])

    print("[✓] Created", ZIP_NAME)

def start_server():
    print("[3/3] Starting download server...")

    print("\n👉 Open 'Ports' tab in Codespaces")
    print("👉 Open port 8000 in browser")
    print(f"👉 Download: http://localhost:8000/{ZIP_NAME}\n")

    subprocess.run([sys.executable, "-m", "http.server", "8000"])

def clean():
    if os.path.exists(DIST_DIR):
        shutil.rmtree(DIST_DIR)

def main():
    if len(sys.argv) < 2:
        print("Usage: python protect_and_serve.py yourfile.py")
        return

    file = sys.argv[1]

    if not os.path.exists(file):
        print("[ERROR] File not found")
        return

    clean()
    run_pyarmor(file)
    zip_output()
    start_server()

if __name__ == "__main__":
    main()
