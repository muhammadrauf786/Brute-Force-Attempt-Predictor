import argparse
import re
import json
import os
import sys
from collections import defaultdict

try:
    import openai
except ImportError:
    openai = None

def parse_logs(log_file: str) -> dict:
    ip_failures = defaultdict(list)
    # Basic auth log parser
    # Example format: "Failed password for invalid user admin from 192.168.1.10 port 5000"
    ip_pattern = r'from\s+(\d+\.\d+\.\d+\.\d+)'
    
    with open(log_file, 'r') as f:
        for line in f:
            if 'Failed' in line or 'failure' in line.lower():
                match = re.search(ip_pattern, line)
                if match:
                    ip = match.group(1)
                    ip_failures[ip].append(line.strip())
    return ip_failures

def mask_ip(ip: str) -> str:
    parts = ip.split('.')
    if len(parts) == 4:
        return f"{parts[0]}.{parts[1]}.XXX.XXX"
    return "XXX.XXX.XXX.XXX"

def analyze_failures(ip: str, failures: list, do_mask: bool) -> dict:
    if not openai:
        return {"ip": mask_ip(ip) if do_mask else ip, "status": "UNKNOWN", "reason": "OpenAI not installed."}
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return {"ip": mask_ip(ip) if do_mask else ip, "status": "UNKNOWN", "reason": "OPENAI_API_KEY not set."}

    openai.api_key = api_key
    
    display_ip = mask_ip(ip) if do_mask else ip
    
    prompt = f"Analyze the following failed login attempts for IP {display_ip}. Is this a 'USER_ERROR' (e.g. forgot password) or 'BRUTE_FORCE' (automated script)? Provide a JSON with 'status' and 'reason'.\n\nLogs:\n" + "\n".join(failures[:15])
    
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a cybersecurity log analyst. Output valid JSON only."},
                {"role": "user", "content": prompt}
            ],
        )
        result = json.loads(response.choices[0].message.content)
        result['ip'] = display_ip
        return result
    except Exception as e:
        return {"ip": display_ip, "status": "ERROR", "reason": f"API Error: {str(e)}"}

def main():
    parser = argparse.ArgumentParser(description="Brute Force Attempt Predictor")
    parser.add_argument("--log", type=str, required=True, help="Path to auth log file")
    parser.add_argument("--threshold", type=int, default=5, help="Minimum failures to analyze")
    parser.add_argument("--mask-ips", action="store_true", help="Mask IPs before sending to OpenAI")
    args = parser.parse_args()

    if not os.path.exists(args.log):
        print(f"Error: {args.log} not found.")
        sys.exit(1)

    ip_failures = parse_logs(args.log)
    report = []
    
    for ip, failures in ip_failures.items():
        if len(failures) >= args.threshold:
            print(f"Analyzing {len(failures)} failures for IP {ip}...")
            analysis = analyze_failures(ip, failures, args.mask_ips)
            analysis['total_failures'] = len(failures)
            report.append(analysis)

    print("\n--- Final Report ---")
    print(json.dumps(report, indent=2))

if __name__ == "__main__":
    main()
