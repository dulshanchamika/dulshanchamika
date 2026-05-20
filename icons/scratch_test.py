import urllib.request

slugs = [
    'Amazon', 'AWS', 'AmazonAWS', 'Amazon-AWS', 'AmazonWebServices', 
    'Amazon_AWS', 'amazonaws', 'amazonwebservices'
]

for slug in slugs:
    try:
        # Using completely unique path for each slug and a fresh cache buster
        url = f'https://img.shields.io/badge/Diag_{slug}-111111?style=for-the-badge&logo={slug}&logoColor=white&cache=unique_{slug}'
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        content = urllib.request.urlopen(req).read().decode('utf-8')
        if 'href=' in content or '<image' in content:
            print(f'SUCCESS Case Slug Found: {slug}')
        else:
            print(f'FAIL: {slug} (Content length: {len(content)})')
    except Exception as e:
        print(f'ERROR {slug}: {e}')
