import json
import urllib.request
import ssl

def main():
    context = ssl._create_unverified_context()

    # 1. Fetch API Key
    url = "https://api-v2.appdeploy.ai/mcp/api-key"
    headers = {"Content-Type": "application/json"}
    payload = {"client_name": "claude-code"}
    
    req = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers=headers, method='POST')
    with urllib.request.urlopen(req, context=context) as response:
        result = json.loads(response.read().decode('utf-8'))
        api_key = result['api_key']
    
    # Save it correctly to .appdeploy
    with open('.appdeploy', 'w', encoding='utf-8') as f:
        json.dump({"api_key": api_key, "endpoint": "https://api-v2.appdeploy.ai/mcp"}, f)
        
    print("Obtained API Key successfully.")

    # 2. Fetch Deploy Instructions
    url = "https://api-v2.appdeploy.ai/mcp"
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "Authorization": f"Bearer {api_key}"
    }
    
    payload = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "tools/call",
        "params": {
            "name": "get_deploy_instructions",
            "arguments": {}
        }
    }
    
    req = urllib.request.Request(url, data=json.dumps(payload).encode('utf-8'), headers=headers, method='POST')
    try:
        with urllib.request.urlopen(req, context=context) as response:
            result = json.loads(response.read().decode('utf-8'))
            with open('instructions.json', 'w') as out:
                json.dump(result, out, indent=2)
            print("Successfully saved instructions to instructions.json")
    except urllib.error.HTTPError as e:
        print("HTTP Error:", e.code)
        print(e.read().decode('utf-8'))

if __name__ == "__main__":
    main()
