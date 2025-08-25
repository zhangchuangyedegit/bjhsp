import requests

# 测试不同端口的API可用性
def test_ports():
    ports = [8000, 8005]
    endpoint = '/api-info'
    
    print('端口测试结果:')
    print('-' * 50)
    
    for port in ports:
        url = f'http://localhost:{port}{endpoint}'
        try:
            response = requests.get(url, timeout=5)
            print(f'端口 {port}: {response.status_code} {response.reason}')
            if response.status_code == 200:
                print(f'  成功访问 {url}')
            else:
                print(f'  访问失败 {url}')
        except Exception as e:
            print(f'端口 {port}: 连接失败 - {str(e)}')
    
    print('-' * 50)

if __name__ == '__main__':
    test_ports()