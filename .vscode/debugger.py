import os
if os.environ.get("CALIBRE_DEVELOP_FROM"):
    print("[CALIBRE_DEVELOP_FROM]: ", os.environ.get("CALIBRE_DEVELOP_FROM"))
    debug_host = "127.0.0.1"
    debug_port = 5678
    debugpy_path = os.path.join(os.path.dirname(os.environ["CALIBRE_DEVELOP_FROM"]), "dev", "debugpy_lib")    
    import sys
    if debugpy_path not in sys.path:
        sys.path.append(debugpy_path)
    try:
        import debugpy
        import shutil
        debugpy.configure(python=shutil.which("python"))
        debugpy.listen((debug_host, debug_port))
        #debugpy.connect((debug_host, debug_port))
        print("DEBUGPY_READY", flush=True)
        debugpy.wait_for_client()   # pause until VS Code attaches
    except Exception as e:
        print("[DEBUGPY]:ERROR - Failed to Start", e)