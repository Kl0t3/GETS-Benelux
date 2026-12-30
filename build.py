"""Builds the NewGRF and the package for BaNaNaS. Usage: python build.py   (needs nml: pip install nml)"""
import os, re, shutil, subprocess, sys, zipfile
os.chdir(os.path.dirname(os.path.abspath(__file__)))
version = re.search(r"Benelux Add-on for GETS ([\d.]+)", open("lang/english.lng", encoding="utf-8").read()).group(1)
out = f"build/GETS-Benelux-{version}"
os.makedirs(out, exist_ok=True)
nmlc = shutil.which("nmlc")
if nmlc is None:
    sys.exit("nmlc not found, install it with: pip install nml")
subprocess.run([nmlc, "benelux.nml", "--grf", f"{out}/benelux_gets.grf", "--quiet"], check=True)
for source, target in (("bananas/readme.txt", "readme.txt"), ("changelog.txt", "changelog.txt"), ("LICENSE", "license.txt")):
    shutil.copy(source, f"{out}/{target}")
with zipfile.ZipFile(f"{out}.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for f in sorted(os.listdir(out)):
        z.write(f"{out}/{f}", f"GETS-Benelux-{version}/{f}")
print(f"{out}.zip: {', '.join(sorted(os.listdir(out)))}")
