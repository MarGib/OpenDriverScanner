import subprocess

def install_driver(inf_path):
    subprocess.run(["pnputil", "/add-driver", inf_path, "/install"], check=True)
