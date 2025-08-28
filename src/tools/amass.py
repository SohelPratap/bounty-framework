import subprocess

def run(domain):
    try:
        output = subprocess.check_output(["amass", "enum", "-passive", "-d", domain], text=True)
        return output.splitlines()
    except Exception as e:
        print(f"Amass error: {e}")
        return []