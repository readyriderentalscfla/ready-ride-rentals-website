import os
from urllib.parse import urlencode
import requests
from flask import Flask, jsonify, request, send_from_directory

app=Flask(__name__,static_folder='.')
HQ_BASE_URL=os.getenv('HQ_BASE_URL','').rstrip('/')
HQ_AUTH_TOKEN=os.getenv('HQ_AUTH_TOKEN','')
HQ_BRAND_ID=os.getenv('HQ_BRAND_ID','1')
HQ_PAYMENT_METHOD_ID=os.getenv('HQ_PAYMENT_METHOD_ID','')
PREVIEW=not (HQ_BASE_URL and HQ_AUTH_TOKEN)

def hq(method,path,params=None,json_body=None):
    if PREVIEW: return None
    r=requests.request(method,f'{HQ_BASE_URL}/{path.lstrip("/")}',params=params,json=json_body,headers={'Authorization':f'Basic {HQ_AUTH_TOKEN}','Accept':'application/json'},timeout=30)
    try: data=r.json()
    except Exception: data={'raw':r.text}
    if not r.ok: raise RuntimeError(data.get('message') or data.get('error') or f'HQ returned {r.status_code}')
    return data

@app.get('/')
def home(): return send_from_directory('.', 'index.html')
@app.get('/booking')
def booking(): return send_from_directory('.', 'booking.html')
@app.get('/api/booking/setup')
def setup():
    if PREVIEW:return jsonify(preview=True,locations=[{'id':1,'name':'Central Florida Pickup'}])
    data=hq('GET','car-rental/reservations/dates',params={'brand_id':HQ_BRAND_ID})
    locations=(data.get('data',data).get('locations',[]) if isinstance(data,dict) else [])
    return jsonify(preview=False,locations=locations,raw=data)
@app.post('/api/booking/availability')
def availability():
    p=request.get_json(force=True); p['brand_id']=HQ_BRAND_ID
    if PREVIEW:return jsonify(vehicle_classes=[{'id':1,'name':'Economy Compact','description':'Fuel-efficient vehicle for delivery and daily driving.','formatted_price':'$65/day or $350/week'},{'id':2,'name':'Full-Size Economy','description':'More passenger and cargo room, subject to availability.','formatted_price':'Live quote required'}])
    return jsonify(hq('POST','car-rental/reservations/dates',params=p))
@app.post('/api/booking/extras')
def extras():
    p=request.get_json(force=True); p['brand_id']=HQ_BRAND_ID
    if PREVIEW:return jsonify(additional_charges=[])
    return jsonify(hq('GET','car-rental/reservations/additional-charges',params=p))
@app.post('/api/booking/quote')
def quote():
    p=request.get_json(force=True); p['brand_id']=HQ_BRAND_ID
    if PREVIEW:return jsonify(formatted_total='Final quote after approval',preview=True)
    return jsonify(hq('POST','car-rental/reservations/additional-charges',params=p))
@app.post('/api/booking/confirm')
def confirm():
    b=request.get_json(force=True); d=b['dates']; v=b['vehicle']; c=b['customer']
    params={**d,'brand_id':HQ_BRAND_ID,'vehicle_class_id':v.get('id') or v.get('vehicle_class_id'),'additional_charges':b.get('extras',[]),'customer_first_name':c['first_name'],'customer_last_name':c['last_name'],'customer_email':c['email'],'customer_phone_number':c['phone_number'],'customer_birthdate':c['birthdate'],'customer_driver_license_number':c['driver_license_number'],'customer_driver_license_expiration_date':c['driver_license_expiration_date'],'customer_state':c['state'],'return_payment_link':'true','set_amount_to_pay_online_from_settings':1}
    if HQ_PAYMENT_METHOD_ID:params['payment_method_id']=HQ_PAYMENT_METHOD_ID
    if PREVIEW:return jsonify(preview=True,message='Preview reservation received')
    return jsonify(hq('POST','car-rental/reservations/confirm',params=params))
@app.get('/health')
def health():return jsonify(ok=True,preview=PREVIEW)
@app.get('/<path:path>')
def static_files(path):return send_from_directory('.',path)
