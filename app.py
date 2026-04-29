#!/usr/bin/env python3
"""
GraphQL OHIP Hotel Reservation System
Postman Orange + DeepSeek Blue Theme
Run: python app.py
Then open: http://localhost:5000
"""

import json
import requests
from datetime import date, timedelta
from flask import Flask, request, jsonify
from flask_cors import CORS
from graphene import ObjectType, String, Int, Boolean, List, Field, Mutation, Schema
from graphene.types import InputObjectType
import graphene

app = Flask(__name__)
CORS(app)

# ============================================================================
# HTML CONTENT
# ============================================================================
HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Versa Hospitality | GraphQL OHIP</title>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{--orange:#FF6C37;--blue:#4D6BFE;--dark:#1A1A2E;--white:#fff;--gray:#F8F9FC;--text:#1E293B;--text-light:#64748B;--success:#10B981;--error:#EF4444;--border:#E2E8F0}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;background:linear-gradient(135deg,var(--gray) 0%,#fff 100%);color:var(--text)}
.header{background:linear-gradient(135deg,var(--blue) 0%,var(--orange) 100%);padding:1rem 2rem;box-shadow:0 4px 6px -1px rgba(0,0,0,0.1);position:sticky;top:0;z-index:100}
.header-content{max-width:1400px;margin:0 auto;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:1rem}
.logo h1{color:white;font-size:1.5rem}
.logo p{color:rgba(255,255,255,0.8);font-size:0.75rem}
.status-badge{display:flex;align-items:center;gap:0.75rem;background:rgba(255,255,255,0.15);padding:0.5rem 1rem;border-radius:2rem}
.status-dot{width:10px;height:10px;border-radius:50%;background:#94A3B8}
.status-dot.authenticated{background:var(--success)}
.container{max-width:1400px;margin:0 auto;padding:1.5rem;display:grid;grid-template-columns:380px 1fr;gap:1.5rem}
.sidebar{background:var(--white);border-radius:1rem;box-shadow:0 4px 6px -1px rgba(0,0,0,0.1);overflow:hidden;position:sticky;top:80px;height:fit-content;max-height:calc(100vh - 100px);overflow-y:auto}
.card{background:var(--white);border-radius:1rem;box-shadow:0 4px 6px -1px rgba(0,0,0,0.1);overflow:hidden}
.card-header{padding:1rem 1.5rem;background:var(--gray);border-bottom:1px solid var(--border)}
.card-header h2{font-size:1.1rem;font-weight:600}
.card-body{padding:1.5rem}
.form-group{margin-bottom:1rem}
.form-row{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-bottom:1rem}
label{display:block;font-size:0.75rem;font-weight:600;color:var(--text-light);margin-bottom:0.25rem;text-transform:uppercase}
input,select{width:100%;padding:0.625rem 0.875rem;border:1px solid var(--border);border-radius:0.5rem;font-size:0.875rem}
input:focus,select:focus{outline:none;border-color:var(--blue);box-shadow:0 0 0 3px rgba(77,107,254,0.1)}
.btn{padding:0.625rem 1.25rem;border:none;border-radius:0.5rem;font-size:0.875rem;font-weight:600;cursor:pointer;display:inline-flex;align-items:center;gap:0.5rem}
.btn-primary{background:linear-gradient(135deg,var(--blue),#3A55E0);color:white}
.btn-primary:hover{transform:translateY(-1px);box-shadow:0 4px 6px -1px rgba(0,0,0,0.1)}
.btn-secondary{background:linear-gradient(135deg,var(--orange),#E55A2A);color:white}
.btn-secondary:hover{transform:translateY(-1px);box-shadow:0 4px 6px -1px rgba(0,0,0,0.1)}
.btn-outline{background:transparent;border:1px solid var(--border);color:var(--text)}
.tabs{display:flex;gap:0.5rem;border-bottom:1px solid var(--border);padding:0 1rem}
.tab{padding:0.75rem 1.25rem;cursor:pointer;border-bottom:2px solid transparent;font-size:0.875rem;font-weight:500}
.tab.active{border-bottom-color:var(--blue);color:var(--blue)}
.tab-content{display:none;padding:1.5rem}
.tab-content.active{display:block}
.log-viewer{background:var(--dark);color:#E2E8F0;font-family:monospace;font-size:0.75rem;padding:1rem;border-radius:0.5rem;height:300px;overflow-y:auto}
.log-entry{padding:0.25rem 0;border-left:3px solid transparent;padding-left:0.5rem}
.log-entry.success{border-left-color:var(--success);color:#86EFAC}
.log-entry.error{border-left-color:var(--error);color:#FCA5A5}
.log-entry.info{border-left-color:var(--blue);color:#93C5FD}
.radio-group{display:flex;gap:1rem;align-items:center}
.radio-group label{display:flex;align-items:center;gap:0.5rem;text-transform:none}
table{width:100%;border-collapse:collapse;font-size:0.875rem}
th,td{padding:0.75rem;text-align:left;border-bottom:1px solid var(--border)}
th{background:var(--gray);font-weight:600}
tr:hover{background:var(--gray)}
@media(max-width:1024px){.container{grid-template-columns:1fr}.sidebar{position:static;max-height:none}}
</style>
</head>
<body>
<div class="header"><div class="header-content"><div class="logo"><h1>🏨 VERSA Hospitality</h1><p>GraphQL · OHIP · Postman Orange + DeepSeek Blue</p></div><div class="status-badge"><div class="status-dot" id="statusDot"></div><span id="statusText">Not Authenticated</span></div></div></div>
<div class="container">
<div class="sidebar"><div class="card-body"><h3 style="margin-bottom:1rem">🔐 Authentication</h3>
<div class="form-group"><label>Grant Type</label><div class="radio-group"><label><input type="radio" name="grantType" value="client_credentials" checked> Client Credentials</label><label><input type="radio" name="grantType" value="password"> Password</label></div></div>
<div class="form-group"><label>Base URL</label><input type="text" id="baseUrl" value="https://mtcs1ua.hospitality-api.ap-singapore-1.ocs.oc-test.com"></div>
<div class="form-group"><label>Token Path</label><input type="text" id="tokenPath" value="/oauth/v1/tokens"></div>
<div class="form-group"><label>App Key</label><input type="password" id="appKey" value="9e325b88-c0c0-4028-bdac-3f73820ed932"></div>
<div class="form-group"><label>Client ID</label><input type="password" id="clientId" value="URM-UAT-URMPMS-mtcs1ua-ARUSHAD"></div>
<div class="form-group"><label>Client Secret</label><input type="password" id="clientSecret" value="a2daf4df-7bce-4608-8443-143f8fd6807a"></div>
<div class="form-group" id="usernameGroup" style="display:none"><label>Username</label><input type="text" id="username"></div>
<div class="form-group" id="passwordGroup" style="display:none"><label>Password</label><input type="password" id="password"></div>
<div class="form-group"><label>Scope</label><input type="text" id="scope" value="urn:opc:hgbu:ws:__myscopes__"></div>
<div class="form-group"><label>Enterprise ID</label><input type="text" id="enterpriseId" value="URMPMS"></div>
<div class="form-group"><label>Hotel ID</label><input type="text" id="hotelId" value="BM"></div>
<button class="btn btn-primary" id="authBtn" style="width:100%">🔐 Authenticate</button>
</div></div>
<div class="main-content"><div class="card">
<div class="tabs"><div class="tab active" data-tab="create">📅 Create</div><div class="tab" data-tab="lookup">🔍 Lookup</div><div class="tab" data-tab="logs">📋 Logs</div></div>
<div class="tab-content active" id="createTab">
<div class="form-row"><div class="form-group"><label>Arrival</label><input type="date" id="arrival"></div><div class="form-group"><label>Departure</label><input type="date" id="departure"></div></div>
<div class="form-row"><div class="form-group"><label>Room Type</label><select id="roomType"><option value="DLX">DLX - Deluxe</option><option value="BV">BV - Beach Villa</option><option value="WV">WV - Water Villa</option></select></div><div class="form-group"><label>Rate Code</label><select id="rateCode"><option value="USD-A">USD-A</option><option value="TIR">TIR</option></select></div></div>
<div class="form-row"><div class="form-group"><label>First Name</label><input type="text" id="firstName" placeholder="Test"></div><div class="form-group"><label>Last Name</label><input type="text" id="lastName" placeholder="Booking"></div></div>
<div class="form-row"><div class="form-group"><label>Adults</label><input type="number" id="adults" value="1"></div><div class="form-group"><label>Children</label><input type="number" id="children" value="0"></div></div>
<div class="form-row"><div class="form-group"><label>Amount</label><input type="text" id="amount" value="250"></div><div class="form-group"><label>Market</label><select id="marketCode"><option value="INT">INT</option><option value="MV">MV</option></select></div></div>
<button class="btn btn-secondary" id="createBtn" style="width:100%">🚀 Create</button>
</div>
<div class="tab-content" id="lookupTab"><button class="btn btn-primary" id="listAllBtn" style="width:100%">📋 List All</button><div id="lookupResult" style="margin-top:1rem"></div></div>
<div class="tab-content" id="logsTab"><div class="log-viewer" id="logViewer"></div><button class="btn btn-outline" id="clearLogsBtn" style="margin-top:0.5rem">Clear</button></div>
</div></div></div>
<script>
const today=new Date();const a=new Date(today);a.setDate(today.getDate()+14);const d=new Date(today);d.setDate(today.getDate()+16);
document.getElementById('arrival').value=a.toISOString().split('T')[0];document.getElementById('departure').value=d.toISOString().split('T')[0];
let authToken=null;
function addLog(msg,t){const ts=new Date().toLocaleTimeString();const l=`[${ts}] ${msg}`;const v=document.getElementById('logViewer');const div=document.createElement('div');div.className=`log-entry ${t||'info'}`;div.textContent=l;v.insertBefore(div,v.firstChild);}
document.getElementById('clearLogsBtn').onclick=()=>{document.getElementById('logViewer').innerHTML='';addLog('Logs cleared','info');};
document.querySelectorAll('input[name="grantType"]').forEach(r=>r.onchange=()=>{const p=r.value==='password';document.getElementById('usernameGroup').style.display=p?'block':'none';document.getElementById('passwordGroup').style.display=p?'block':'none';});
document.querySelectorAll('.tab').forEach(t=>t.onclick=()=>{document.querySelectorAll('.tab').forEach(x=>x.classList.remove('active'));document.querySelectorAll('.tab-content').forEach(x=>x.classList.remove('active'));t.classList.add('active');document.getElementById(t.dataset.tab+'Tab').classList.add('active');});
function getConfig(){return{base_url:document.getElementById('baseUrl').value,token_path:document.getElementById('tokenPath').value,grant_type:document.querySelector('input[name="grantType"]:checked').value,app_key:document.getElementById('appKey').value,client_id:document.getElementById('clientId').value,client_secret:document.getElementById('clientSecret').value,scope:document.getElementById('scope').value,enterprise_id:document.getElementById('enterpriseId').value,hotel_id:document.getElementById('hotelId').value,username:document.getElementById('username').value,password:document.getElementById('password').value};}
document.getElementById('authBtn').onclick=async()=>{const cfg=getConfig();addLog('Authenticating...','info');const q=`mutation{auth(auth:{base_url:"${cfg.base_url}",token_path:"${cfg.token_path}",grant_type:"${cfg.grant_type}",app_key:"${cfg.app_key}",client_id:"${cfg.client_id}",client_secret:"${cfg.client_secret}",scope:"${cfg.scope}",enterprise_id:"${cfg.enterprise_id}",hotel_id:"${cfg.hotel_id}",username:"${cfg.username}",password:"${cfg.password}"}){success message access_token}}`;try{const r=await fetch('/graphql',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q})});const res=await r.json();if(res.data?.auth?.success){authToken=res.data.auth.access_token;document.getElementById('statusDot').classList.add('authenticated');document.getElementById('statusText').textContent='Authenticated ✓';addLog('Success!','success');}else{addLog('Failed','error');}}catch(e){addLog('Error: '+e.message,'error');}};
document.getElementById('createBtn').onclick=async()=>{if(!authToken){addLog('Authenticate first','error');return;}const cfg=getConfig();const res={arrival:document.getElementById('arrival').value,departure:document.getElementById('departure').value,room_type:document.getElementById('roomType').value,rate_code:document.getElementById('rateCode').value,guest_first:document.getElementById('firstName').value||'Test',guest_last:document.getElementById('lastName').value||'Booking',adults:parseInt(document.getElementById('adults').value)||1,children:parseInt(document.getElementById('children').value)||0,amount:document.getElementById('amount').value||'250',currency_code:'USD',market_code:document.getElementById('marketCode').value,source_code:'FIT',guarantee_code:'ALT-DEF',booking_medium:'Direct',payment_method:'CA',profile_id:''};const q=`mutation{createReservation(auth:{base_url:"${cfg.base_url}",token_path:"${cfg.token_path}",grant_type:"${cfg.grant_type}",app_key:"${cfg.app_key}",client_id:"${cfg.client_id}",client_secret:"${cfg.client_secret}",scope:"${cfg.scope}",enterprise_id:"${cfg.enterprise_id}",hotel_id:"${cfg.hotel_id}",username:"${cfg.username}",password:"${cfg.password}"},reservation:{arrival:"${res.arrival}",departure:"${res.departure}",room_type:"${res.room_type}",rate_code:"${res.rate_code}",guest_first:"${res.guest_first}",guest_last:"${res.guest_last}",adults:${res.adults},children:${res.children},amount:"${res.amount}",currency_code:"${res.currency_code}",market_code:"${res.market_code}",source_code:"${res.source_code}",guarantee_code:"${res.guarantee_code}",booking_medium:"${res.booking_medium}",payment_method:"${res.payment_method}",profile_id:""}){success status_code message reservation_id}}`;addLog(`Creating for ${res.guest_first}...`,'info');try{const r=await fetch('/graphql',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q})});const res2=await r.json();if(res2.data?.createReservation?.success){addLog(`✓ Created! ID: ${res2.data.createReservation.reservation_id}`,'success');}else{addLog(`✗ Failed`,'error');}}catch(e){addLog('Error: '+e.message,'error');}};
document.getElementById('listAllBtn').onclick=async()=>{if(!authToken){addLog('Authenticate first','error');return;}const cfg=getConfig();const q=`query{getReservations(auth:{base_url:"${cfg.base_url}",token_path:"${cfg.token_path}",grant_type:"${cfg.grant_type}",app_key:"${cfg.app_key}",client_id:"${cfg.client_id}",client_secret:"${cfg.client_secret}",scope:"${cfg.scope}",enterprise_id:"${cfg.enterprise_id}",hotel_id:"${cfg.hotel_id}",username:"${cfg.username}",password:"${cfg.password}"}){total reservations{confirmation_number guest_name arrival_date departure_date room_type status amount}}}`;addLog('Fetching...','info');try{const r=await fetch('/graphql',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({query:q})});const res=await r.json();const list=res.data?.getReservations?.reservations||[];const c=document.getElementById('lookupResult');if(list.length===0){c.innerHTML='<div class="log-entry info">No reservations</div>';}else{let h='<table><thead><tr><th>Conf</th><th>Guest</th><th>Arrival</th><th>Departure</th><th>Room</th><th>Status</th><th>Amount</th></tr></thead><tbody>';list.forEach(r=>{h+=`<tr><td>${r.confirmation_number||'—'}</td><td>${r.guest_name}</td><td>${r.arrival_date}</td><td>${r.departure_date}</td><td>${r.room_type}</td><td>${r.status}</td><td>${r.amount}</td></tr>`;});h+='</tbody></table>';c.innerHTML=h;addLog(`Found ${list.length}`,'success');}}catch(e){addLog('Error: '+e.message,'error');}};
addLog('Ready! Click Authenticate','info');
</script>
</body>
</html>'''

# ============================================================================
# GraphQL Types
# ============================================================================
class AuthResponse(ObjectType):
    success = Boolean()
    message = String()
    access_token = String()

class ReservationResult(ObjectType):
    success = Boolean()
    status_code = Int()
    location = String()
    message = String()
    reservation_id = String()

class ReservationInfo(ObjectType):
    confirmation_number = String()
    guest_name = String()
    arrival_date = String()
    departure_date = String()
    room_type = String()
    status = String()
    amount = String()

class ReservationList(ObjectType):
    total = Int()
    reservations = List(ReservationInfo)

class ReservationInput(InputObjectType):
    arrival = String(required=True)
    departure = String(required=True)
    room_type = String(required=True)
    rate_code = String(required=True)
    guest_first = String(required=True)
    guest_last = String(required=True)
    adults = Int(default_value=1)
    children = Int(default_value=0)
    amount = String(default_value="250")
    currency_code = String(default_value="USD")
    market_code = String(default_value="INT")
    source_code = String(default_value="FIT")
    guarantee_code = String(default_value="ALT-DEF")
    booking_medium = String(default_value="Direct")
    payment_method = String(default_value="CA")
    profile_id = String(default_value="")

class AuthInput(InputObjectType):
    base_url = String(required=True)
    token_path = String(default_value="/oauth/v1/tokens")
    grant_type = String(default_value="client_credentials")
    app_key = String(required=True)
    client_id = String(required=True)
    client_secret = String(required=True)
    scope = String(required=True)
    enterprise_id = String(required=True)
    hotel_id = String(required=True)
    username = String()
    password = String()

# ============================================================================
# OHIP Client
# ============================================================================
class OHIPClient:
    @staticmethod
    def get_token(auth):
        path = auth.token_path if auth.token_path.startswith('/') else '/' + auth.token_path
        url = f"{auth.base_url.rstrip('/')}{path}"
        headers = {'Content-Type': 'application/x-www-form-urlencoded', 'x-app-key': auth.app_key}
        if auth.enterprise_id:
            headers['x-enterpriseId'] = auth.enterprise_id
        if auth.grant_type == 'client_credentials':
            data = {'grant_type': 'client_credentials', 'scope': auth.scope}
            if auth.enterprise_id:
                data['enterpriseId'] = auth.enterprise_id
        else:
            data = {'grant_type': 'password', 'username': auth.username, 'password': auth.password, 'scope': auth.scope}
            if auth.enterprise_id:
                data['enterpriseId'] = auth.enterprise_id
        r = requests.post(url, headers=headers, data=data, auth=(auth.client_id, auth.client_secret), timeout=30)
        return r.json().get('access_token') if r.status_code == 200 else None
    
    @staticmethod
    def create_reservation(token, auth, res):
        url = f"{auth.base_url.rstrip('/')}/rsv/v1/hotels/{auth.hotel_id}/reservations"
        headers = {'Content-Type': 'application/json', 'Accept': 'application/json', 'Authorization': f'Bearer {token}', 'x-app-key': auth.app_key, 'x-hotelid': auth.hotel_id}
        payload = {
            'reservations': {'reservation': [{
                'sourceOfSale': {'sourceType': 'PMS', 'sourceCode': auth.hotel_id},
                'roomStay': {
                    'arrivalDate': res.arrival, 'departureDate': res.departure,
                    'guestCounts': {'adults': res.adults, 'children': res.children},
                    'roomRates': [{
                        'roomType': res.room_type, 'ratePlanCode': res.rate_code, 'roomTypeCharged': res.room_type,
                        'numberOfUnits': 1, 'start': res.arrival, 'end': res.departure,
                        'marketCode': res.market_code, 'sourceCode': res.source_code, 'fixedRate': True,
                        'guestCounts': {'adults': res.adults, 'children': res.children},
                        'total': {'amountBeforeTax': res.amount},
                        'rates': {'rate': [{
                            'start': res.arrival, 'end': res.departure, 'shareDistributionInstruction': 'Full',
                            'base': {'amountBeforeTax': res.amount, 'currencyCode': res.currency_code},
                            'total': {'amountBeforeTax': res.amount}
                        }]}
                    }],
                    'guarantee': {'onHold': False, 'guaranteeCode': res.guarantee_code},
                    'bookingMedium': res.booking_medium,
                },
                'reservationGuests': [{'profileInfo': {'profile': {'customer': {'personName': [{'nameType': 'Primary', 'givenName': res.guest_first, 'surname': res.guest_last}]}}}}],
                'reservationPaymentMethods': [{'paymentMethod': res.payment_method, 'folioView': '1'}],
                'hotelId': auth.hotel_id, 'reservationStatus': 'Reserved',
            }]}
        }
        r = requests.post(url, headers=headers, json=payload, timeout=30)
        location = r.headers.get('Location', '')
        rid = location.split('/')[-1] if location else ''
        return {'success': r.status_code < 400, 'status_code': r.status_code, 'location': location, 'reservation_id': rid, 'message': 'Created' if r.status_code < 400 else f'HTTP {r.status_code}'}
    
    @staticmethod
    def get_reservations(token, auth):
        url = f"{auth.base_url.rstrip('/')}/rsv/v1/hotels/{auth.hotel_id}/reservations"
        headers = {'Accept': 'application/json', 'Authorization': f'Bearer {token}', 'x-app-key': auth.app_key, 'x-hotelid': auth.hotel_id}
        r = requests.get(url, headers=headers, timeout=30)
        if r.status_code != 200:
            return {'total': 0, 'reservations': []}
        data = r.json()
        reservations = []
        for item in data.get('reservations', {}).get('reservationInfo', []):
            conf = ''
            for idobj in item.get('reservationIdList', []):
                if idobj.get('type') == 'Confirmation':
                    conf = idobj.get('id', '')
                    break
            guest = item.get('reservationGuest', {})
            gname = f"{guest.get('givenName', '')} {guest.get('surname', '')}".strip()
            rs = item.get('roomStay', {})
            rate = rs.get('rateAmount', {})
            reservations.append({'confirmation_number': conf, 'guest_name': gname or '—', 'arrival_date': rs.get('arrivalDate', '—'), 'departure_date': rs.get('departureDate', '—'), 'room_type': rs.get('roomType', '—'), 'status': item.get('reservationStatus', '—'), 'amount': rate.get('amount', '—')})
        return {'total': len(reservations), 'reservations': reservations}

# ============================================================================
# GraphQL Mutations & Queries
# ============================================================================
class AuthenticateMutation(Mutation):
    class Arguments: auth = AuthInput(required=True)
    Output = AuthResponse
    def mutate(root, info, auth):
        token = OHIPClient.get_token(auth)
        if token:
            return AuthResponse(success=True, message='Authenticated', access_token=token[:20] + '...')
        return AuthResponse(success=False, message='Failed', access_token=None)

class CreateReservationMutation(Mutation):
    class Arguments: auth = AuthInput(required=True); reservation = ReservationInput(required=True)
    Output = ReservationResult
    def mutate(root, info, auth, reservation):
        token = OHIPClient.get_token(auth)
        if not token:
            return ReservationResult(success=False, status_code=401, message='Auth failed')
        result = OHIPClient.create_reservation(token, auth, reservation)
        return ReservationResult(**result)

class Query(ObjectType):
    get_reservations = Field(ReservationList, auth=AuthInput(required=True))
    def resolve_get_reservations(root, info, auth):
        token = OHIPClient.get_token(auth)
        if not token:
            return ReservationList(total=0, reservations=[])
        result = OHIPClient.get_reservations(token, auth)
        return ReservationList(total=result['total'], reservations=[ReservationInfo(**r) for r in result['reservations']])

class Mutation(ObjectType):
    authenticate = AuthenticateMutation.Field()
    create_reservation = CreateReservationMutation.Field()

schema = Schema(query=Query, mutation=Mutation)

# ============================================================================
# Routes
# ============================================================================
@app.route('/')
def index():
    return HTML

@app.route('/graphql', methods=['POST'])
def graphql():
    data = request.get_json()
    result = schema.execute(data.get('query'), variable_values=data.get('variables'))
    return jsonify(result.data)

if __name__ == '__main__':
    print('\n' + '='*60)
    print('🚀 GraphQL OHIP Server Running')
    print('='*60)
    print('📍 Frontend: http://localhost:5000')
    print('📍 GraphQL API: http://localhost:5000/graphql')
    print('='*60 + '\n')
    app.run(debug=True, host='0.0.0.0', port=5000)
