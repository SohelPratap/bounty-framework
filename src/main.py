import argparse
import yaml
import os
from tools import crtsh, chaos, amass
from utils.merger import merge_results

# Load config
with open("config.yaml") as f:
    config = yaml.safe_load(f)

# CLI args
parser = argparse.ArgumentParser(description="Bounty Framework")
parser.add_argument("--domain", required=True, help="Target domain")
parser.add_argument("--tools", help="Comma-separated list of tools to run")
args = parser.parse_args()

# Determine which tools to run
selected_tools = args.tools.split(",") if args.tools else [t for t,v in config['tools'].items() if v]

# Create output folder
os.makedirs(f"output/{args.domain}", exist_ok=True)

results = []

if "crtsh" in selected_tools:
    results += crtsh.run(args.domain)
if "chaos" in selected_tools:
    results += chaos.run(args.domain)
if "amass" in selected_tools:
    results += amass.run(args.domain)

# Merge & deduplicate
final_results = merge_results(results)

# Save output
with open(f"output/{args.domain}/raw_subs.txt", "w") as f:
    f.write("\n".join(final_results))

print(f"[+] Found {len(final_results)} subdomains for {args.domain}")