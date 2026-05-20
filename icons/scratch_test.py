import urllib.request

slugs = [
    'aws', 'amazon', 'amazonaws', 'amazon-aws', 'amazonwebservices', 
    'amazon-web-services', 'awslambda', 'amazonec2', 'amazon-webservices'
]

for slug in slugs:
    try:
        # Using cache-busting unique paths
        url = f'https://img.shields.io/badge/Test_{slug}-111111?style=for-the-badge&logo={slug}&logoColor=white'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        content = urllib.request.urlopen(req).read().decode('utf-8')
        if 'href=' in content or '<image' in content:
            print(f'SUCCESS: {slug}')
        else:
            print(f'FAIL: {slug}')
    except Exception as e:
        print(f'ERROR {slug}: {e}')
