import os
import sys
import time
import string
import random
import requests
import base64
from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_v1_5

os.system('cls' if os.name == 'nt' else 'clear')

def logo(sleep):
    lg = '''
\033[0;33m ____  __.__                            ___________           .__   
\033[0;34m|    |/ _|  |__ _____    ____    ____   \__    ___/___   ____ |  |  
\033[1;34m|      < |  |  \\__  \  /    \  / ___\    |    | /  _ \ /  _ \|  |  
\033[1;36m|    |  \|   Y  \/ __ \|   |  \/ /_/  >   |    |(  <_> |  <_> )  |__
\033[1;35m|____|__ \___|  (____  /___|  /\___  /    |____| \____/ \____/|____/
              \/    \/     \/     \//_____/                               
     \033[1;31m/** Info **/
     \033[1;31m © Copyright By: \033[1;33mNguyễn An Khang 
     \033[1;31m - Zalo Admin: \033[1;33m0568115698 
     \033[1;31m - Group Zalo: \033[1;33m https://zalo.me/g/mvbgqk983
     -> \033[1;31m Tool: \033[1;36m Auto reg acc garena verify email\n\n'''
    for p in lg:
        sys.stdout.write(p)
        sys.stdout.flush()
        time.sleep(0.001)
    time.sleep(sleep)

logo(1)
token = 'web-test-20250727sBxjN'
prxoff = False
apiproxy = False
randompw = False
raw_user = input('\033[1;32m Nhập username(ex khang): \033[1;33m')
raw_pass = input('\033[1;32m Nhập password(enter để random): \033[1;33m')
start_num = input('\033[1;32m Nhập số bắt đầu cho username (ex 100 để bắt đầu từ kew100): \033[1;33m')
try:
    start_num = int(start_num)
except:
    print('\033[1;31m Số bắt đầu phải là số nguyên !! ', end='\r')
    time.sleep(2)
    start_num = 0  # Default to 0 if invalid input

def random_pw():
    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    special = "!@#*^"
    all_chars = uppercase + lowercase + digits
    password = random.choices(all_chars, k=9)  # 9 random characters from letters and digits
    password.append(random.choice(special))  # Add one special character at the end
    random.shuffle(password[:-1])  # Shuffle all but the last character
    return ''.join(password)

if raw_pass == '':
    try:
        bnhiu = int(input('\033[1;32m -> Sao bao nhiêu acc thì đổi pass 1 lần: \033[1;33m'))
    except:
        print('\033[1;31m Số acc phải là số nguyên !! ',end='\r')
        time.sleep(2)
    randompw = True
else:
    raw_pass = raw_pass

print('\033[1;32m--- Chọn phương thức nhập proxy ---')
print('\033[1;31m[\033[1;37m1\033[1;31m]\033[1;33m Nhập từ file TXT')
print('\033[1;31m[\033[1;37m2\033[1;31m]\033[1;33m Nhập từ API key (chỉ hỗ trợ wwproxy.com)')
print('\033[1;31m[\033[1;37m3\033[1;31m]\033[1;33m Không sử dụng proxy') 

while True:
    try:
        lc = int(input('\033[1;36m Nhập lựa chọn: \033[1;33m'))
        if lc == 1:
            while True:
                try:
                    tf = input('\033[1;32m Nhập file chứa proxy http: \033[1;33m')
                    pr = open(tf).read().split('\n')
                    pr = [p for p in pr if p.strip()]  # Remove empty lines
                    if not pr:
                        print('\033[1;31m File proxy trống !! ', end='\r')
                        time.sleep(2)
                        continue
                    break
                except:
                    print('\033[1;31m Không tìm thấy file đã nhập !!? ', end='\r')
                    time.sleep(2)
            break
        elif lc == 2:
            while True:
                user_api_key = input('\033[1;32m Nhập User API key WWProxy.com: \033[1;33m')
                getkey = requests.get('https://wwproxy.com/api/client/key/list?user_api_key='+user_api_key)
                if 'success' in getkey.text:
                    list_key = getkey.json()['data']
                    break
                else:
                    print('\033[1;31m User API Key không hợp lệ ', end ='\r')
                    time.sleep(2)
            hethan = 0
            conhan = 0
            key_ch = []
            for key in list_key:
                if key['expiredFlag'] == True:
                    hethan += 1
                else:
                    conhan += 1
                    key_ch.append(key['uuid']+' | HSD: '+key['expiredTime'])
            print(f'\033[1;32m Thành công, tìm thấy {str(conhan)} key proxy hợp lệ ! ')
            for x in key_ch:
                print('\033[1;37m '+x)
            apiproxy = True
            break
        elif lc == 3:
            prxoff = True
            break
        else:
            print('\033[1;31m Không tìm thấy lựa chọn !! ')
            time.sleep(2)
    except:
        print('\033[1;31m Lựa chọn phải là số !! ',end='\r')
        time.sleep(2)

while True:
    try:
        sla = int(input('\033[1;32m Nhập số acc muốn register: \033[1;33m'))
        break
    except:
        print('\033[1;31m Số acc phải là số nguyên !! ',end='\r')
        time.sleep(2)

while True:
    try:
        filename = input('\033[1;32m Nhập tên file lưu acc (không cần đuôi .txt): \033[1;33m')
        if not filename:
            print('\033[1;31m Tên file không được để trống !! ',end='\r')
            time.sleep(2)
            continue
        filename = filename + '.txt'
        break
    except:
        print('\033[1;31m Lỗi nhập tên file !! ',end='\r')
        time.sleep(2)

os.system('cls' if os.name == 'nt' else 'clear')
logo(0.0000001)
start = '\033[1;31m############################..\033[1;33mRUNNING\033[1;31m..#########################'
for a in start:
    sys.stdout.write(a)
    sys.stdout.flush()
    time.sleep(0.005)
print()

solanreg = 0
solandatpass = 0
num = start_num  # Initialize num with start_num
listproxy = []
last_proxy_time = 0  # Track the last time a proxy was fetched
current_proxy = None  # Track the current proxy
proxy_blocked = False  # Track if the current proxy is blocked

for _ in range(sla):
    if randompw == True:
        if solandatpass == 0:
            raw_pass = random_pw()
            solandatpass += 1
        elif solandatpass == bnhiu-1:
            solandatpass = 0
        else:
            solandatpass += 1
    else:
        pass
    s = requests.Session()
    hck = {
        'Host': 'dd.garena.com',                                          'content-length': '4972',
        'sec-ch-ua-platform': '"Android"',
        'user-agent': 'Mozilla/5.0 (Linux; Android 10; CPH1979 Build/QP1A.190711.020) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.7204.168 Mobile Safari/537.36',
        'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Android WebView";v="138"',
        'content-type': 'application/x-www-form-urlencoded',
        'sec-ch-ua-mobile': '?1',
        'accept': '*/*',
        'origin': 'https://sso.garena.com',
        'x-requested-with': 'mark.via.gp',
        'sec-fetch-site': 'same-site',
        'sec-fetch-mode': 'cors',
        'sec-fetch-dest': 'empty',
        'referer': 'https://sso.garena.com/',
        'accept-language': 'vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7',
        'priority': 'u=1, i',
    }
    datack = 'jspl=qiNu9IR4jhXWD3r05hY_mZYI1QUsL-pEUvaQTi9WQKvZo9OeufsL3-jEwve0VDFEGjTwFPMpcCCwsC9v1z5VNsaw340uVR8YCBz7ppG-m98Cf6gvh25tnHSYHqewvd2L5Cpzn2LqsdCeENF6jjxV2rRiJlE6CtkPtUEXkczpcm8ZrCrzDpEBnlajiyxkXTDXvvlk-lpz-TIu9hWSqGpo0nuwIFiifPYjbyfVOAq0cTg6MMO9bDDAlxzhOkVE6LkTrAI3cULYz9gsgtVE53bRLbxarywyxF3o6RQcF1rhhB3d8NpW3V26qLi87wJUOqG4NzpqPW1DVilISQQ6k3Ls2weaJLJgOtnenOei_M6lgdiyGh3O3vyYzccLgXEgygHS5OUqdXQxXoh__32p3GTBqVYXGL6L8rlPeZZnBYfD8W8_DgkLYy_fuQFbeEn6XdygF-NAQSfjghiC3OZErlHZPmGGtsbuhkgwDT2zIwlJgm7QlV9jE2P5Vw3A6Esy3TSftBzrM2wJbd-F6_BpeQMiDvGOLUre62i9zfH0OVBHNzgJ2ayF93ox7kpuuA3M_hadECFy3O6jjLRIA7-qanADtLHr6Dr7KAqYQS2ITYKNXLahqZrPbIUieVjpSijt2BXG0286Fn4AUP6EO9qUitq0EpD3JMTPbhj5O06L8w-gW09hkyUcDly3MjokFMk_7RywfGX-KsBBkrkVgMjFv5M9jIOShR7kqxVQ_KEQXm4xkyJb9VeYKQ0AmUEvzFkNiKCC2edfQEBH1igYPAKzP5FbrUhER1MD7ZeywwVb_9FE34bc_JzbTdsGPlnrTY_hi22eGpiqPzev93n-RyBINAljttLEOjkc1fo7Iw03ZohNDsvwIEUDHDALZ2Ii_D3Z3G8p8tugu3Z8Zm1oPVsmmMy-eqbX5uLKtSx-zNuxqx0WEecYwjzGHXydueh2Y24LXczUx6zv5JUMSEMG1e_2LlNP4mXvAeOtHQESRSSbY3osin_F2pxPLsUzIji8fn4oxUmIzcMUjAuTsBQCXhMcdfnupK6YlKH8RA02tPSocr2Tzv2Ns8zO1sMaflplLo-tHA9Ds4OIcsK3pdM6I1NEj2uViZssg6EV33FrphWx65DJczzw8fOFsh3boBiBuIAOBCSXcZ7H9_BCJgxhNqpr485OewyF9QeuPgPi6V_ezxE5kOlsU6idDv5Il8TnuXnt3NrlbaeQQo4vO_QnLIgAD92HvdDyczor5b1TiE2OkVX3NJnfyx8wx-7E-WHJYdrtNpj_A8QAAoslsELzf5VxGdH7L9VCheaad4MxxnNVNDGxb7tXuAEoRp_xsd40qZgLh_yLi7HNKo4ob5cTxSc3m2vvoeZepvlPAYJXddkFv7NZKFfSwj-V2XnjuxuW3xEVE1jC9FyHGhdQeHugulRnvR5ZWzQnmHomCDLRtrLfgjrwz2f-jUYondMzMYdO-aQgwxtEW6bRempjBzmrLf-CsnQStIuE4ZXd8Axza1F65l5hsTwNc57qRhVXFUgYauvsusTP17-IPVFdm0NhMQo5hPeP5RCCdiRZrs0pDcipPuKfJidcYfPn8sl6erKzxHQORGCj6FcuAuebFwCh3b9m13e0zCF8WfshR3AzhOcmfMslmU5evCs5IreA-VsfJV1192NuisESe8p4vlhxwiY_1DfwkGoHdzVi2tWNg-rTsQPP9qNVMZvSFWO40g4cu7C3vF8MlZNoFnvDQEWpkKrsP4fi9lc-W5AR95AKAPaend-npxlxvSSERJudvuLPXQ0ILmnydJ_NGNH3gh07BlvjRWcZ3_qbie9RP6PjDVAI4I9stn6RbrbN1JY1cbY1kOL6pDe02Wgn6kDouNJEbAokj3HWnHZbrjex-AEerU3GFyUKtw_yFy0wu4AhfaPrMldZTpTC-5L39ZpS5zipHVXvjNtei9mE34G1iikL5M28flWnpsB8Hx_WAtZ5mvTNNg1Zrftzbb37KstC4LnW1BsdYR4U2VGA5zo4QBhmapvWZbh37eXvEILnld9GvbQjbk8hysDjHn8hKj_IQ39Yx34qTCEEaXnF5JHVOyg2HNkcj8u_wTbliy02u9du1oyqyBgiD87k6ZyBOaGgP-F7P_FP0Sos6iRf3Y05V8yvDWZaGJ2TigxCullNWUluGh0zaPEKRshfZk20ReNVe7ms7n9UtVgX2VsC4GSPLfYtRVdC2odnZw_PcNB_Mtv506q2JiDfi8Hthv4BEec95qKGozc6WCwYngGKSrfcqluMn6DI5t6JoUJPI2U43w39BpLQkz5MXlY0vTU8a7ZJIzjIUxQcU66OQyoB3kbpiJoK21UTE-nRylkD3pBKn2JoHIAhxD9F4jwwTKo0T1rkdNDtdwOTcQIusiqny0bmzY5JWftJ809n5s7swzs-msEXEHlzHVZWlVLQ77ZaEtHb5jP9ZccFu4bjMzpjc8ni7XpW0xhnVoNYcLgFuh4dig3-FMeCZu0du8osKkHPd5hFUGLUajA9JImEtDL2NreBYvCh21nC2GEpkBnkIq8xwuztDsvGTmLR6Aomaj_x32UhkcCDeexx0dwMwKL8_bTHhD2VdHIyb3hsYkFdwiiDjRtmkz_EB854MyaI8XvTc9ylfbjgdBnUpIEjfVeScPYjv8I9C91Vtf052r4Kj6bxpIxeWljsuCgK1oF6WuKKGD-XVFL8MmGlRhZ-G8BYRzTv-tJ0zjBToX9onaNnlhbBhv_XvPj9SryIqVeV-lvS_sQ7wZ_6Cc1Z6ts7E_mSVo9eQ9-8NHatBp_CaGhKgokmqHh8SWUL9DARqDHWiuhd9t4iufKym2tSbR2MH_cFdIGsiqx45TpshzWhuWLnd7iICymjO-NMHA-bpQ5bXhZ8YED51A0Ba_psLVE-A2Xo-S0cEun5LwNBRczk_i48n2ExBjnPv6u_VAzM0LAvMVAUuFitjxhvwwsEkKzGn2f9oxxi32gIuDuKC_WvNzew3kODc-lOXAI3qE620gsG5Q5AF_jIGkZasWNK__MhniaXF2CdM2g06gCXYvVC5T8oMuiI_BS-IorEnuU4zo0qQOyNHs-4fevIewObo-exj0CSIwNiubWvW9tPgiRbousnhrOudrVCqLMOsQU0x6GpwQy-TdXh8lZ7vzJabUl2fnKYKRn8BRYxQkshdhDjCTvBiFxq11AvBrPhzam9RmRrxxCtiM_4DQtzUSz6IuNXqqLtESVk50EiWGRjfPaG6i3tTnthrGaV1eMZeh8twLjE2bcMGlSRnknlpfZYjgF-tagYgELSUjhGAWUqpjKEpGnjq_Rbo7jGjJ1I72t49S8U-Ig0m3Gklki3dqOdAPSceuBybg4XLvsbxTAMayLEhPz7QRZ3cEAnbb8lNhtbL-WEfN4Hfm9MIzo_S2Nn-7-Qt91eBDj1JOfW4bqBsGMDy5GB9FyVzeyb0LoA3AhivWabqnXllvaIlehLnBvrICiH6IB5egeaItQWzfDCDX4M8bNAqMpnC6GO_lDXg63TJhfWs4cuYNy3Pdv5zqRaXojPVo5jB_JfqzoXr3XtJsuCZcw3pRbLvVrzLLaek1Rgx7WjEnG1nPY_wfQ-DtA1Czu_laUFo1uvwmMFlobWX_L2o_FsiyaSNZPQ-jIrDSAdKx_toHT03JUau7SwrDSPxG2A_53xTRrfzQ3h2QVQcQaS2SMGRAhc_qw4VNdTIZgPMpdeq8aOoaeX2Ux1lKXrTcDfWgkEKebCEmMMvvf3Id75ZNGJ_-xpMLgQS9KMfTtlkNJ5BRSceZfZxb0iquNHZqPJk75nHyZxsLrb2940NA9L0XjChCM1Smqn3b7cYPMGyXGnRQcyVBOJdAAvWR9dQ1z5z3nxNsZJQrJlE_znUFw5Csc9rkE2E3fE8hFMydbUInoh5W7FYyQ1_7GW5mC6E2hDZ8oLOoIcvZWchq0WePSAQwO5U7zH1HFujByelDVsLFwSZlYtAJ5Lx-np39BaEG3YURY8hI_jX2COu54khLeuOFEktkMabnxKcYz7AA2GuDnwxPB5W-RyJfpIfC0IAPQ_ko2TULetbcVfv_XFJMpO2O3QKpdO37xIH2jVUHVFIRT4b1UWPYJKCNgvW0sq1zxSqtmxMcssGsAiETzB2_0pPIiVgbcJ7koIM8nihXjudbZCI0ai4gUR5IQNBNcOB0kGiDm0YkNNhxfMshcF5SUc-JWQt-8VQYiwoTzTamwf0H4e2DrsMLXLZf-JehndmdxxB2fnaFuSIUvgv-3Qo1mJeANWh4UtxGS55aRUoNYOAJ7SdbfUbi4njTCT6zSRbAthLIcgLHiqAGZraV8z9huXnShA_PZkksVmHfGpbo1hE4BeKE6KSng-1TZefuJv54bcdy9Wtrau37in4gocEX_HxGsjOYdQ0wc4pIFyWodb1B7XJuyJdEFO4l6_6kqxhOPkj9lAUevtU9dsh0Fx4fno71fGtB5SgNw0M0RG_IMzEsYQ0F-8eSCkwVq2qsbqn_GXL5bTeHTcot7_5Iok2aH2irb-ZhwjfC6idfAwRSmTGC5L-zIIiSEBNW6A-rpdgod3lKvI69Y-Ihh7GBjxk5gfXl2jOpknGdme9vljz5PBWsBt0o3xFQbxpJGuWdYvl-0pSJMpGPFNGtz9iF9hEmTHdlkoTOeDtaMxxLIuyXs2CyO9vLw_ZwB25whjy-SvLE3JF9kGlQwLU11ayhdG0uhFec53nLEVe7NtcpiHjY0vAG6BcKLBIOOiYIv_hLWC9-3iMQIUs2E3-ntc16P4gpr7XXdhDVh9El73n2RjORXVPaRQi0v7lOhZ2aq&eventCounters=%5B%5D&jsType=ch&cid=4D3E8Orn5SmhW_2qy00k2HXnPDMXi_d~0AL~90lMsGaUdAxQ5l2SQyAHviOgnfmY1SijwQZLZfadJ1bpq7~EmbISOpjF7MJzSe~VhY34cdH9gQ7fLh~ZdD1VvB3VnArO&ddk=AE3F04AD3F0D3A462481A337485081&Referer=https%253A%252F%252Faccount.garena.com%252F&request=%252F&responsePage=origin&ddv=5.1.8'
    while True:
        try:
            if prxoff == True:
                proxies = {}
                proxy = ' không có '
            elif apiproxy == True:
                if not key_ch:  # Check if key_ch is empty
                    print('\033[1;31m Hết key proxy hợp lệ !! ', end='\r')
                    time.sleep(2)
                    exit()
                # Check if 60 seconds have passed to fetch a new proxy
                current_time = time.time()
                if current_proxy is None or (current_time - last_proxy_time >= 60 and not proxy_blocked):
                    while True:
                        keysd = random.choice(key_ch).split(' | ')[0]
                        getproxy = requests.get(f'https://wwproxy.com/api/client/proxy/available?key={keysd}&provinceId=-1')
                        try:
                            if 'success' in getproxy.text:
                                proxy = getproxy.json()['data']['proxy']
                                if proxy not in listproxy:
                                    listproxy.append(proxy)
                                print('\033[1;32m Lấy thành công proxy: \033[1;36m'+proxy+'\033[1;32m | Proxy hiện có: \033[1;37m'+str(len(listproxy)))
                                current_proxy = proxy
                                last_proxy_time = time.time()  # Update last proxy time
                                proxy_blocked = False  # Reset block status
                                break
                            else:
                                print('\033[1;37m '+getproxy.json()['message'].split('. ')[1], end='\r')
                                time.sleep(2)
                        except:
                            print('\033[1;37m '+getproxy.json()['message'].split('. ')[1], end='\r')
                            time.sleep(2)
                else:
                    proxy = current_proxy  # Continue using the current proxy
                    if not proxy_blocked:
                        print('\033[1;32m Sử dụng proxy hiện tại: \033[1;36m'+proxy)
                proxies = {
                    'http': 'http://'+proxy,
                    'https': 'http://'+proxy,
                }
            else:
                if not pr:  # Check if proxy list is empty
                    print('\033[1;31m Hết proxy trong file !! ', end='\r')
                    time.sleep(2)
                    exit()
                # Check if 60 seconds have passed to select a new proxy
                current_time = time.time()
                if current_proxy is None or (current_time - last_proxy_time >= 60):
                    proxy = random.choice(pr)
                    if proxy not in listproxy:
                        listproxy.append(proxy)
                    print('\033[1;32m Lấy thành công proxy từ file: \033[1;36m'+proxy+'\033[1;32m | Proxy hiện có: \033[1;37m'+str(len(listproxy)))
                    current_proxy = proxy
                    last_proxy_time = time.time()  # Update last proxy time
                else:
                    proxy = current_proxy  # Continue using the current proxy
                    print('\033[1;32m Sử dụng proxy hiện tại: \033[1;36m'+proxy)
                proxies = {
                    'http': 'http://'+proxy,
                    'https': 'http://'+proxy,
                }
            
            getck = requests.post('https://dd.garena.com/js/', headers=hck, data=datack, proxies=proxies, timeout=2).json()
            ck = getck['cookie']
            hcheck = {
                'Host': 'sso.garena.com',
                'Connection': 'keep-alive',
                'sec-ch-ua-full-version-list': '',
                'sec-ch-ua-platform': '"Android"',
                'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Android WebView";v="138"',
                'sec-ch-ua-model': '""',
                'sec-ch-device-memory': '4',
                'sec-ch-ua-mobile': '?1',
                'sec-ch-ua-arch': '""',
                'User-Agent': 'Mozilla/5.0 (Linux; Android 10; CPH1979 Build/QP1A.190711.020) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.7204.168 Mobile Safari/537.36',
                'Accept': 'application/json, text/plain, */*',
                'X-Requested-With': 'mark.via.gp',
                'Sec-Fetch-Site': 'same-origin',
                'Sec-Fetch-Mode': 'cors',
                'Sec-Fetch-Dest': 'empty',
                'Referer': 'https://sso.garena.com/universal/register?redirect_uri=https://sso.garena.com/universal/login?app_id=10100%26redirect_uri=https%253A%252F%252Faccount.garena.com%252F%26locale%3Dvi-VN&locale=vi-VN',
                'Accept-Encoding': 'gzip, deflate, br, zstd',
                'Accept-Language': 'vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7',
                'Cookie': ck
            }
            
            public_key = '''-----BEGIN PUBLIC KEY-----
MIGfMA0GCSqGSIb3DQEBAQUAA4GNADCBiQKBgQDR7FHnzqB8syM62mAJAG7z6/ie
/Vz3eq0hEFHQCAd9xxQocrjDbulx1LNox5wTprvLibVRqDCMaPcXZMFRnerZC1YO
Ems2U3VwDMWi5s+B4qD+6jG1PB+NPzrlIt+asZtcDDkdmX1t5WgHMoubvV9tCOpH
YUBgF34S9lvbldXW4wIDAQAB
-----END PUBLIC KEY-----'''

            rsa_key = RSA.import_key(public_key)
            cipher = PKCS1_v1_5.new(rsa_key)
            encrypted_bytes = cipher.encrypt(raw_pass.encode())
            password = encrypted_bytes.hex()
            
            header = {
                'Content-Type': 'application/json',
            }
            
            data1 = {
                'query': 'mutation {introduceSession {id, expiresAt, addresses {address}}}',
            }
            
            while True:
                while True:
                    laydomain = s.post('https://dropmail.me/api/graphql/'+token, headers=header, json=data1)
                    session_id = laydomain.json()['data']['introduceSession']['id']
                    email = laydomain.json()['data']['introduceSession']['addresses'][0]['address']
                    if 'mimimail.me' in email:
                        pass
                    else:
                        break
                
                c_email = s.get(f'https://sso.garena.com/api/register/check?email={email}&format=json', headers=hcheck, proxies=proxies, timeout=5)
                if 'captcha' in c_email.text:
                    if not proxy_blocked and apiproxy:
                        proxy_blocked = True
                        remaining_time = 60 - (time.time() - last_proxy_time)
                        if remaining_time > 0:
                            print(f'\033[1;37m IP bị chặn, Proxy: {proxy} | Đợi {remaining_time:.1f}s để đổi proxy')
                        else:
                            print(f'\033[1;37m IP bị chặn, Proxy: {proxy} | Đổi proxy ngay')
                    if apiproxy and proxy in listproxy:
                        listproxy.remove(proxy)
                    elif not apiproxy and proxy in pr:
                        pr.remove(proxy)
                    current_proxy = None  # Reset current proxy
                    break  # Exit inner loop to select new proxy
                elif 'blacklisted' in c_email.text:
                    print('\033[1;31m Domain bị chặn | ', email)
                elif 'result' in c_email.text:
                    print('\033[1;32m Domain hợp lệ | \033[1;37m', email)
                    break
                else:
                    print('\033[1;33m Lỗi không xác định !!? phản hồi: ', c_email.text)
            
            if 'captcha' in c_email.text:
                continue  # Retry with new proxy
            
            # Select username starting from start_num
            username = raw_user + str(num)
            while True:
                c_user = s.get(f'https://sso.garena.com/api/register/check?username={username}&format=json', headers=hcheck, proxies=proxies, timeout=5).text
                if 'existed' in c_user:
                    print(f'\033[1;31m Username đã tồn tại | {username}')
                    num += 1
                    username = raw_user + str(num)
                elif 'captcha' in c_user:
                    if not proxy_blocked and apiproxy:
                        proxy_blocked = True
                        remaining_time = 60 - (time.time() - last_proxy_time)
                        if remaining_time > 0:
                            print(f'\033[1;37m IP bị chặn, Proxy: {proxy} | Đợi {remaining_time:.1f}s để đổi proxy')
                        else:
                            print(f'\033[1;37m IP bị chặn, Proxy: {proxy} | Đổi proxy ngay')
                    if apiproxy and proxy in listproxy:
                        listproxy.remove(proxy)
                    elif not apiproxy and proxy in pr:
                        pr.remove(proxy)
                    current_proxy = None  # Reset current proxy
                    break  # Exit inner loop to select new proxy
                elif 'result' in c_user:
                    print('\033[1;32m Username hợp lệ | \033[1;37m', username)
                    break
                else:
                    print('\033[1;33m Lỗi không xác định !!? phản hồi: ', c_user)
            
            if 'captcha' in c_user:
                continue  # Retry with new proxy
            
            headers = {
                "Connection": "keep-alive",
                "sec-ch-ua-platform": "\"Android\"",
                "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Android WebView\";v=\"138\"",
                "sec-ch-device-memory": "4",
                "sec-ch-ua-mobile": "?1",
                "User-Agent": "Mozilla/5.0 (Linux; Android 10; CPH1979 Build/QP1A.190711.020) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.7204.168 Mobile Safari/537.36",
                "Accept": "application/json, text/plain, */*",
                "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
                "Origin": "https://sso.garena.com",
                "X-Requested-With": "mark.via.gp",
                "Sec-Fetch-Site": "same-origin",
                "Sec-Fetch-Mode": "cors",
                "Sec-Fetch-Dest": "empty",
                "Referer": "https://sso.garena.com/universal/register?redirect_uri=https://sso.garena.com/universal/login?app_id=10100%26redirect_uri=https%253A%252F%252Faccount.garena.com%252F%26locale%3Dvi-VN&locale=vi-VN",
                "Accept-Encoding": "gzip, deflate, br, zstd",
                "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
                "Cookie": ck
            }
            
            data = {
                "username": username,
                "email": email,
                "locale": "vi-VN",
                "format": "json",
                "id": "1753431966385"
            }
            
            send_code = s.post('https://sso.garena.com/api/send_register_code_email', headers=headers, data=data, proxies=proxies, timeout=5).text
            if 'result' in send_code:
                print(f'\033[1;32m Gửi mã thành công | \033[1;37m{email}')
            elif 'captcha' in send_code:
                if not proxy_blocked and apiproxy:
                    proxy_blocked = True
                    remaining_time = 60 - (time.time() - last_proxy_time)
                    if remaining_time > 0:
                        print(f'\033[1;37m IP bị chặn, Proxy: {proxy} | Đợi {remaining_time:.1f}s để đổi proxy')
                    else:
                        print(f'\033[1;37m IP bị chặn, Proxy: {proxy} | Đổi proxy ngay')
                if apiproxy and proxy in listproxy:
                    listproxy.remove(proxy)
                elif not apiproxy and proxy in pr:
                    pr.remove(proxy)
                current_proxy = None  # Reset current proxy
                continue  # Retry with new proxy
            else:
                print('\033[1;33m Lỗi không xác định !!? phản hồi: ', send_code)
            
            data2 = {
                'query': 'query ($id: ID!) {session(id:$id) { addresses {address}, mails{rawSize, fromAddr, toAddr, downloadUrl, text, headerSubject}} }',
                'variables': {
                    'id': session_id,
                },
            }
            
            dem = 0
            while True:
                checkinbox = s.post('https://dropmail.me/api/graphql/'+token, headers=header, json=data2, timeout=5).json()
                mails = checkinbox['data']['session']['mails']
                if mails == []:
                    print(' \033[1;31m Đang đợi thư •°° ',end='\r')
                    time.sleep(1)
                    print(' \033[1;32m Đang đợi thư ••°',end='\r')
                    time.sleep(1)
                    print(' \033[1;33m Đang đợi thư •••',end='\r')
                    time.sleep(1)
                    dem += 1
                    if int(dem) >= 5:
                        print('\033[1;37m Quá số lần đợi mã!', end='\r')
                        time.sleep(1)
                        nhanma = False
                        code = '000000'
                        break
                    continue
                else:
                    try:
                        email_text = mails[0]['text']
                        print(f'\033[1;33m Nội dung email: {email_text[:100]}...')
                        if 'đăng ký:\n ' in email_text:
                            code = email_text.split('đăng ký:\n ')[1].split('\n')[0]
                            print(f'\033[1;32m Mã xác thực là: \033[1;37m{code}')
                            break
                        else:
                            print(f'\033[1;31m Lỗi: Không tìm thấy chuỗi "đăng ký:\\n " trong email!')
                            nhanma = False
                            code = '000000'
                            break
                    except Exception as e:
                        print(f'\033[1;31m Lỗi khi xử lý email: {str(e)} | Nội dung email: {email_text[:100]}...')
                        nhanma = False
                        code = '000000'
                        break
            
            headers_reg = {
                "Host": "sso.garena.com",
                "Connection": "keep-alive",
                "sec-ch-ua-full-version-list": "",
                "sec-ch-ua-platform": "\"Android\"",
                "sec-ch-ua": "\"Not)A;Brand\";v=\"8\", \"Chromium\";v=\"138\", \"Android WebView\";v=\"138\"",
                "sec-ch-ua-model": "",
                "sec-ch-device-memory": "4",
                "sec-ch-ua-mobile": "?1",
                "sec-ch-ua-arch": "",
                "User-Agent": "Mozilla/5.0 (Linux; Android 10; CPH1979 Build/QP1A.190711.020) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.7204.168 Mobile Safari/537.36",
                "Accept": "application/json, text/plain, */*",
                "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8",
                "Origin": "https://sso.garena.com",
                "X-Requested-With": "mark.via.gp",
                "Sec-Fetch-Site": "same-origin",
                "Sec-Fetch-Mode": "cors",
                "Sec-Fetch-Dest": "empty",
                "Referer": "https://sso.garena.com/universal/register?redirect_uri=https://sso.garena.com/universal/login?app_id=10100%26redirect_uri=https%253A%252F%252Faccount.garena.com%252F%26locale%3Dvi-VN&locale=vi-VN",
                "Accept-Encoding": "gzip, deflate, br, zstd",
                "Accept-Language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
                "Cookie": ck,
            }
            
            data3 = {
                "username": username,
                "email": email,
                "email_otp": code,
                "password": password,
                "location": "VN",
                "locale": "vi-VN",
                "redirect_uri": "https://sso.garena.com/universal/login?app_id=10100&redirect_uri=https%3A%2F%2Faccount.garena.com%2F&locale=vi-VN",
                "format": "json",
                "id": "1753598563371"
            }
            
            reg = s.post('https://sso.garena.com/api/register', headers=headers_reg, data=data3, proxies=proxies, timeout=5)
            try:
                if 'username' in reg.text:
                    user_reg = reg.json()['username']
                    uid = reg.json()['uid']
                    ht_reg = f'{user_reg}|{raw_pass}|{email}'
                    solanreg += 1
                    print(f'\033[1;31m[\033[1;33m{solanreg}\033[1;31m] \033[1;36m Hoàn Thành \033[1;37m| UID: {uid} | {ht_reg} | Proxy: {proxy}')
                    open(filename,'a').write(ht_reg+'\n')
                    num += 1  # Increment num only on successful registration
                    break
                elif 'otp_wrong' in reg.text:
                    print('\033[1;31m Thất Bại | '+email+' | Lí do: không nhận được mã')
                    # Do not increment num, retry with same username
                else:
                    print('\033[1;33m Lỗi không xác định !!? phản hồi: ', reg.json())
                    # Do not increment num, retry with same username
            except:
                print('\033[1;33m Lỗi không xác định !!? phản hồi: ', reg.json())
                # Do not increment num, retry with same username
        except Exception as e:
            print(f'\033[1;31m Proxy die: {proxy} | Error: {str(e)}')
            if apiproxy and proxy in listproxy:
                listproxy.remove(proxy)
                current_proxy = None  # Reset current proxy if it fails
                proxy_blocked = False  # Reset block status
            elif not apiproxy and proxy in pr:
                pr.remove(proxy)
                current_proxy = None  # Reset current proxy if it fails
            continue  # Retry with a new proxy