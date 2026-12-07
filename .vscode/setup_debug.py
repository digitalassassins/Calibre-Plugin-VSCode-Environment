import glob
import json
import os
import platform
import subprocess
import sys

def main(workspace):
    workspace = os.path.abspath(workspace)
    develop = os.environ.get("CALIBRE_DEVELOP_FROM")
    if not develop:
        sys.exit("CALIBRE_DEVELOP_FROM environment variable is not set")
    dev_dir = os.path.join(os.path.dirname(develop), "dev")

    # debugpy, installed once
    lib = os.path.join(dev_dir, "debugpy_lib")
    if not os.path.isdir(lib):
        os.makedirs(lib, exist_ok=True)
        subprocess.check_call(
            [sys.executable, "-m", "pip", "install", "debugpy", "--target", lib]
        )

    # import name comes from plugin-import-name-<name>.txt
    matches = glob.glob(os.path.join(workspace, "plugin-import-name-*.txt"))
    if not matches:
        sys.exit("No plugin-import-name-*.txt found in " + workspace)
    prefix, suffix = "plugin-import-name-", ".txt"
    name = os.path.basename(matches[0])[len(prefix):-len(suffix)]

    # link calibre_plugins/<name> -> the workspace, for Pylance
    links_root = os.path.join(dev_dir, "plugin-links")
    link = os.path.join(links_root, "calibre_plugins", name)
    os.makedirs(os.path.dirname(link), exist_ok=True)
    if not os.path.lexists(link):
        if platform.system() == "Windows":
            # a junction needs no admin rights, unlike os.symlink on Windows
            subprocess.check_call(["cmd", "/c", "mklink", "/J", link, workspace])
        else:
            os.symlink(workspace, link, target_is_directory=True)

    # the search paths added to .vscode/settings.json
    paths = [develop, links_root]
    settings_path = os.path.join(workspace, ".vscode", "settings.json")
    try:
        data = {}
        if os.path.isfile(settings_path):
            with open(settings_path, encoding="utf-8") as f:
                data = json.load(f)
    except ValueError:
        print("settings.json has comments, so add these to python.analysis.extraPaths:")
        for p in paths:
            print("  ", p)
        return
    extra = data.setdefault("python.analysis.extraPaths", [])
    for p in paths:
        if p not in extra:
            extra.append(p)
    with open(settings_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

if __name__ == "__main__":
    main(sys.argv[1])