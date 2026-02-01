import requests
import json

# We'll use a simplified list of ad domains for this example
EASYLIST_URL = "https://pgl.yoyo.org/adservers/serverlist.php?hostformat=hosts&showintro=0&mimetype=plaintext"

def generate_rules():
    print("Fetching ad domains...")
    response = requests.get(EASYLIST_URL)
    domains = response.text.splitlines()
    
    rules = []
    rule_id = 1
    
    for domain in domains:
        # Clean up the line (remove '127.0.0.1' prefix if present)
        domain = domain.replace("127.0.0.1 ", "").strip()
        
        if not domain or domain.startswith("#"):
            continue
            
        # Create a Manifest V3 compatible rule
        rule = {
            "id": rule_id,
            "priority": 1,
            "action": { "type": "block" },
            "condition": {
                "urlFilter": domain,
                "resourceTypes": ["script", "image", "xmlhttprequest", "sub_frame"]
            }
        }
        rules.append(rule)
        rule_id += 1
        
        # Chrome has a limit on static rules (usually 30,000)
        if rule_id > 20000: 
            break

    with open('rules.json', 'w') as f:
        json.dump(rules, f, indent=2)
    
    print(f"Successfully created rules.json with {len(rules)} rules!")

if __name__ == "__main__":
    generate_rules()