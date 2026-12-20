
import os
import shutil

SOURCE = "BeknunAirDrop-1.0.0"
TARGET = "."

FILES = ["pom.xml", "src", ".github", "README.md"]

try:
    if not os.path.isdir(SOURCE):
        raise FileNotFoundError(
            f"Nie znaleziono folderu: {SOURCE}"
        )

    for name in FILES:
        src_path = os.path.join(SOURCE, name)
        dst_path = os.path.join(TARGET, name)

        if not os.path.exists(src_path):
            print(f"⚠️ Pominięto: {name}")
            continue

        if os.path.exists(dst_path):
            if os.path.isdir(dst_path):
                shutil.rmtree(dst_path)
            else:
                os.remove(dst_path)

        shutil.move(src_path, dst_path)
        print(f"✅ Przeniesiono: {name}")

    print("\n✅ SUCCESS! PROJECT READY")

except Exception as error:
    print(f"\n❌ ERROR: {error}")
