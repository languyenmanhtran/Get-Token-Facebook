import base64, urllib.parse, subprocess, re, random, string, json, time, sys, io, requests, uuid, pyotp, base64, struct, os
from time import sleep
from pystyle import Colors, Colorate
from pystyle import *
from rich.console import Console
from rich.table import Table
from Crypto.Cipher import AES, PKCS1_v1_5
from Crypto.PublicKey import RSA
from Crypto.Random import get_random_bytes
console = Console()
user_agent = "Mozilla/5.0 (Linux; Android 15; NX789J Build/AQ3A.240812.002) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.7559.109 Mobile Safari/537.36"

banner = Colorate.Horizontal(
    Colors.red_to_white,
    f"""
  _____     ____  _____  ____    ____  _________  
 |_   _|   |_   \|_   _||_   \  /   _||  _   _  | 
   | |       |   \ | |    |   \/   |  |_/ | | \_| 
   | |   _   | |\ \| |    | |\  /| |      | |     
  _| |__/ | _| |_\   |_  _| |_\/_| |_    _| |_    
 |________||_____|\____||_____||_____|  |_____|   
                                                  
══════════════════════════════════════════════
 🔐 LNMT x KST | PRIVATE TOOL
══════════════════════════════════════════════
 Admin   : LNMT x KST
 Contact : zalo.me/0823141207 / 0949170264
 Policy  : Không share • Không bán lại
──────────────────────────────────────────────
 Telegram : t.me/languyenmanhtran
 Github   : github.com/languyenmanhtran
 Web Bio  : languyenmanhtran.netlify.app
══════════════════════════════════════════════
"""
)
def echo(text):
	for i in range(len(text)):
		sys.stdout.write(text[i])
		sys.stdout.flush()
		sleep(0.0001)
	print()
class Facebook:
	def Encpassword(self, password):
	#=====================================
	# 1. ENCODE PASSWORD
	#=====================================
		try:
			url = 'https://b-graph.facebook.com/pwd_key_fetch'
			params = {
				'version': '2',
				'flow': 'CONTROLLER_INITIALIZATION',
				'method': 'GET',
				'fb_api_req_friendly_name': 'pwdKeyFetch',
				'fb_api_caller_class': 'com.facebook.auth.login.AuthOperations',
				'access_token': '438142079694454|fc0a7caa49b192f64f6f5a6d9643bb28'
			}
			response = requests.post(url, params=params).json()
			public_key, key_id = response.get('public_key'), str(response.get('key_id', '25'))
			rand_key = get_random_bytes(32)
			iv = get_random_bytes(12)
			pubkey = RSA.import_key(public_key)
			cipher_rsa = PKCS1_v1_5.new(pubkey)
			encrypted_rand_key = cipher_rsa.encrypt(rand_key)
			cipher_aes = AES.new(rand_key, AES.MODE_GCM, nonce=iv)
			current_time = int(time.time())
			cipher_aes.update(str(current_time).encode("utf-8"))
			encrypted_passwd, auth_tag = cipher_aes.encrypt_and_digest(password.encode("utf-8"))
			buf = io.BytesIO()
			buf.write(bytes([1, int(key_id)]))
			buf.write(iv)
			buf.write(struct.pack("<h", len(encrypted_rand_key)))
			buf.write(encrypted_rand_key)
			buf.write(auth_tag)
			buf.write(encrypted_passwd)
			encoded = base64.b64encode(buf.getvalue()).decode("utf-8")
			return f"#PWD_FB4A:2:{current_time}:{encoded}"
		except Exception as e:
			raise Exception(f"Lỗi khi mã hóa mật khẩu: {e}")
	#=====================================
	# 2. GET MACHINE ID
	#=====================================
	def _generate_machine_id():
		return ''.join(random.choices(string.ascii_letters + string.digits, k=24))
	#=====================================
	# 3. MAIN
	#=====================================
	def __init__(self, email=None, password=None, auth=None, machine_id="_2KxZzOokdiTAQGEsqoFdRJk"):
		self.email = email
		self.password = self.Encpassword(password)
		self.auth = auth.replace(" ", "")
		self.URL = "https://b-graph.facebook.com/auth/login"
		self.API_KEY = "882a8490361da98702bf97a021ddc14d"
		self.SIG = "214049b9f17c38bd767de53752b53946"
		self.device_id = str(uuid.uuid4())
		self.adid = str(uuid.uuid4())
		self.secure_family_device_id = str(uuid.uuid4())
		self.machine_id = machine_id 
		self.jazoest = ''.join(random.choices(string.digits, k=5))
		self.sim_serial = ''.join(random.choices(string.digits, k=20))
		self.HEADERS = {
			"content-type": "application/x-www-form-urlencoded",
			"x-fb-net-hni": "45201",
			"zero-rated": "0",
			"x-fb-sim-hni": "45201",
			"x-fb-connection-quality": "EXCELLENT",
			"x-fb-friendly-name": "authenticate",
			"x-fb-connection-bandwidth": "78032897",
			"x-tigon-is-retry": "False",
			"authorization": "OAuth null",
			"x-fb-connection-type": "WIFI",
			"x-fb-device-group": "3342",
			"priority": "u=3,i",
			"x-fb-http-engine": "Liger",
			"x-fb-client-ip": "True",
			"x-fb-server-cluster": "True",
			"x-fb-request-analytics-tags": '{"network_tags":{"product":"350685531728","retry_attempt":"0"},"application_tags":"unknown"}',
			"user-agent": "Dalvik/2.1.0 (Linux; U; Android 9; 23113RKC6C Build/PQ3A.190705.08211809) [FBAN/FB4A;FBAV/417.0.0.33.65;FBPN/com.facebook.katana;FBLC/vi_VN;FBBV/480086274;FBCR/MobiFone;FBMF/Redmi;FBBD/Redmi;FBDV/23113RKC6C;FBSV/9;FBCA/x86:armeabi-v7a;FBDM/{density=1.5,width=1280,height=720};FB_FW/1;FBRV/0;]"
		}
	#=====================================
	# 4. LOGIN 
	#=====================================
	def Login(self, ID):
		self.data = {
			'email' : self.email,
			'password' : self.password,
			'generate_session_cookies' : '1',
			'locale' : 'vi_VN',
			'client_country_code' : 'VN',
			'access_token' : ID,
			"api_key": self.API_KEY,
			"adid": self.adid,
			"account_switcher_uids": f'["{self.email}"]',
			"source": "login",
			"machine_id": self.machine_id,
			"jazoest": self.jazoest,
			"meta_inf_fbmeta": "V2_UNTAGGED",
			"fb_api_req_friendly_name": "authenticate",
			"fb_api_caller_class": "Fb4aAuthHandler",
			"sig": self.SIG
		}
		result = requests.post(self.URL, headers=self.HEADERS, data=self.data).json()
		if 'error' in result:
			error_data = result.get('error', {}).get('error_data', {})
			if 'login_first_factor' in error_data and 'uid' in error_data:
				if not self.auth:
					twofactor_code = input("Input Code(Nếu dính thiết bị lạ): ")
				else:
					twofactor_code = pyotp.TOTP(self.auth).now()
				data = {
					'locale': 'vi_VN',
					'format': 'json',
					'email': self.email,
					'device_id': self.device_id,
					'access_token': ID,
					'generate_session_cookies': 'true',
					'generate_machine_id': '1',
					'twofactor_code': twofactor_code,
					'credentials_type': 'two_factor',
					'error_detail_type': 'button_with_disabled',
					'first_factor': error_data['login_first_factor'],
					'password': self.password,
					'userid': error_data['uid'],
					'machine_id': error_data['login_first_factor']
				}
				result = requests.post(self.URL, headers=self.HEADERS, data=data).json()
		if 'access_token' in result:
			Access_Token = result.get('access_token')
			cookies_string = "; ".join(f"{c['name']}={c['value']}" for c in result.get("session_cookies", []))
			return {'status':200, 'data':{'cookies':cookies_string, 'token':Access_Token}}
		else:
			return {'status':401, 'msg':result['error'].get('message', 'Unknown error')}
	
def parse_auth_line(line: str) -> dict:
	parts = [p.strip() for p in line.strip().split("|")]
	if len(parts) != 3:
		print("❌ Lỗi: Định dạng không hợp lệ (email|password|auth)")
		raise SystemExit(1)
	email, password, auth = parts
	if not email or not password or not auth:
		print("❌ Lỗi: Thiếu email / password / auth")
		raise SystemExit(1)
	return {"email": email,"password": password,"auth": auth}

def get_uid_from_cookie(cookies: str) -> str | None:
	match = re.search(r"c_user=(\d+)", cookies)
	return match.group(1) if match else None




def parse_accounts(text: str):
    accounts = []
    lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
    for idx, line in enumerate(lines, start=1):
        parts = [p.strip() for p in line.split("|")]
        email, password, auth = parts
        accounts.append({
            "email": email,
            "password": password,
            "auth": auth
        })

    return accounts

# ================== MAIN TOOL ==================
def enrich_cookie(cookie: str, user_agent: str) -> str:
    if not cookie:
        return ""

    presence_value = f'C{{"t3":[],"utc3":{int(time.time()*1000)},"v":1}}'
    presence = urllib.parse.quote(presence_value)

    ua_encoded = urllib.parse.quote(user_agent, safe="")
    ua_b64 = base64.b64encode(user_agent.encode()).decode()

    return (
        f"presence={presence}; "
        f"{cookie}; "
        f"_uafec={ua_encoded}; "
        f"useragent={ua_b64}"
    )
def run_multi_login(input_text: str, Appid: str):
	accounts = parse_accounts(input_text)
	for acc in accounts:
		email = acc["email"]
		password = acc["password"]
		auth = acc["auth"]
		try:
			result = Facebook(email, password, auth).Login(Appid)
			if result.get("status") == 200:
				data = result["data"]
				token = data.get("token", "")
				cookie = data.get("cookies", "")
				uid = get_uid_from_cookie(cookie)
				console.print(f"""= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = 
[bold green]✔ STATUS[/bold green]  : [bold cyan]SUCCESS[/bold cyan]

[bold yellow]👤 UID[/bold yellow]     : [white]{uid}[/white]

[bold magenta]🔑 TOKEN[/bold magenta]  : 
[bright_magenta]{token}[/bright_magenta]

[bold blue]🍪 COOKIES[/bold blue] : 
[bright_white]{enrich_cookie(cookie, user_agent)}[/bright_white]
""")
			else:
				console.print(f"""= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = 
[bold red]✖ STATUS[/bold red]  : [bold bright_red]FAILED[/bold bright_red]

[bold yellow]📧 EMAIL[/bold yellow]    : [dim]{email}[/dim]

[bold red]🧨 ERROR[/bold red] : [bright_red]{result['msg']}[/bright_red]
""")
		except Exception as e:
			console.print(f"""= = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = = 
[bold red]✖ STATUS[/bold red]  : [bold bright_red]FAILED[/bold bright_red]

[bold yellow]📧 EMAIL[/bold yellow]    : [dim]{email}[/dim]

[bold red]🧨 ERROR[/bold red] : [bright_red]{e}[/bright_red]
""")

def input_multiline():
    console.print("[bold cyan]Dán danh sách account (Enter x2 để chạy):[/bold cyan]")
    lines = []
    while True:
        line = input()
        if not line.strip():
            break
        lines.append(line)
    return "\n".join(lines)






def main():
	os.system('clear')
	echo(banner)
	apps = [
		("Facebook Android", "EAAAAU",  "350685531728|62f8ce9f74b12f84c123cc23437a4a32"),
		("Facebook iPhone",  "EAAAAAY", "6628568379|c1e620fa708a1d5696fb991c1bde5662"),
		("Facebook Lite",    "EAAD6V7", "275254692598279|585aec5b4c27376758abb7ffcb9db2af"),
		("Messenger Android (Dev)", "EAACLA", "181425161904154|95a15d22a0e735b2983ecb9759dbaf91"),
		("Messenger Android", "EAADO1", "256002347743983|374e60f8b9bb6b8cbb30f78030438895"),
		("Ads Manager Android", "EAAGO", "438142079694454|fc0a7caa49b192f64f6f5a6d9643bb28"),
		("Ads Manager iOS", "EAAVB", "1479723375646806|afb3e4a6d8b868314cc843c21eebc6ae"),
		("Messenger Lite", "EAAC2S", "200424423651082|2a9918c6bcd75b94cefcbb5635c6ad16"),
		("Page Windows", "EAAQR", "1174099472704185|0722a7d5b5a4ac06b11450f7114eb2e9"),
		("Messenger Kids", "EAAI7", "628551730674460|b9693d3e013cfb23ec2c772783d14ce8"),
		("Messenger iPhone", "EAADYP", "237759909591655|0f140aabedfb65ac27a739ed1a2263b1"),
	]
	table = Table(title="CHỌN DẠNG TOKEN", show_lines=True)
	table.add_column("STT", style="cyan", justify="center")
	table.add_column("LOẠI", style="green")
	table.add_column("PREFIX", style="yellow")
	for i, app in enumerate(apps, start=1):
		table.add_row(str(i), app[0], app[1])
	console.print(table)
	try:
		choice = int(console.input("[bold cyan]Chọn số > [/bold cyan]"))
		if 1 <= choice <= len(apps):
			app_id = apps[choice - 1][2]
			text = input_multiline()
			run_multi_login(text, app_id)
		else:
			console.print("[bold red]❌ Lựa chọn không hợp lệ[/bold red]")
	except ValueError:
		console.print("[bold red]❌ Vui lòng nhập số[/bold red]")

main()
