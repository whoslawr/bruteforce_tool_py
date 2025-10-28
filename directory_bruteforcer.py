import requests

target_url = input('[+] Enter target url: ')
file_name = input('[+] Enter the name of the directories file: ')

def requests(url):
    try:
        return requests.get('https://' + url)
    except requests.exceptions.ConnectionError:
        pass

file = open(file_name, 'r')

for line in file:
    directory = line.strip()
    full_url = target_url + '/' + directory
    response = requests(full_url)
    if response:
        print(f'[+] Discovered directory at: {full_url}')
