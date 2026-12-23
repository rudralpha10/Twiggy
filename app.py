import json, math, time, secrets, threading
from pathlib import Path
from typing import Literal
from pydantic import BaseModel, Field, ValidationError
from starlette.responses import JSONResponse, FileResponse
from mcp.server.fastmcp import FastMCP

root=Path(__file__).parent
def load(name):
    return {x['id']:x for x in json.loads((root/'twiggy_genie_v1'/f'{name}.json').read_text())}
R,D=load('restaurants'),load('dishes')
cities=sorted({r['city'] for r in R.values()})
users={}
lock=threading.RLock()
import accounts
import asyncio
class Profile(BaseModel):
    address:str=""
    city:str
    diet:Literal['veg','eggetarian','nonveg','jain']
    allergens:list[str]=[]
    budget:int=Field(default=500,gt=0)
    lat:float|None=Field(None,ge=-90,le=90)
    lng:float|None=Field(None,ge=-180,le=180)

def issue(p):
    if p.city not in cities: raise ValueError('Unknown city')
    places=[r for r in R.values() if r['city']==p.city]
    for k in ['lat','lng']:
        if getattr(p,k) is None:setattr(p,k,sum(r[k] for r in places)/len(places))
    token=secrets.token_urlsafe()
    users[token]=dict(profile=p,cart={},orders={},preview=None)
    return token

def eligible(p,d):
    r=R[d['restaurant_id']]
    if not r['is_open'] or r['city']!=p.city:return False
    if p.diet=='jain' and not d['jain_friendly']:return False
    if d['veg_type']!='veg' and not (p.diet=='nonveg' or p.diet=='eggetarian' and d['veg_type']=='egg'):return False
    tags={a.strip().lower().replace(' ','_').removesuffix('s') for a in p.allergens}
    if 'nut' in tags:tags.update(['peanut','tree_nut'])
    if 'milk' in tags:tags.add('dairy')
    return not tags.intersection(d['allergens']+[d['veg_type']])

def eta(p,d):
    r=R[d['restaurant_id']]
    dy=111*(p.lat-r['lat'])
    dx=111*math.cos(math.radians(p.lat))*(p.lng-r['lng'])
    return d['prep_minutes']+math.ceil(math.hypot(dx,dy)*3)

def cart(u):
    items=[dict(D[k],quantity=v) for k,v in u['cart'].items()]
    return dict(city=u['profile'].city,budget=u['profile'].budget,items=items,total=sum(x['price']*x['quantity'] for x in items))

def execute(u,action,**a):
    p=u['profile']
    if action in ['search_restaurants','get_menu']:
        items=[]
        for d in D.values():
            r=R[d['restaurant_id']]
            if a.get('restaurant_id') and r['id']!=a['restaurant_id']:continue
            if not eligible(p,d):continue
            if a.get('veg_only') and d['veg_type']!='veg':continue
            if a.get('cuisine','').lower() not in r['cuisine'].lower() or r['rating']<a.get('min_rating',0):continue
            if d['price']>min(p.budget,a.get('max_price',p.budget)) or eta(p,d)>a.get('max_eta',999):continue
            if d['spice_level']<a.get('min_spice',1):continue
            if a.get('query','').lower() not in (r['name']+' '+r['cuisine']+' '+d['name']).lower():continue
            items.append(dict(d,restaurant=r['name'],cuisine=r['cuisine'],eta=eta(p,d)))
        return dict(items=sorted(items,key=lambda x:-x["rating"])[:80])
    if action=='view_cart':return cart(u)
    if action=='add_to_cart':
        k=a['dish_id']
        n=a.get('quantity',1)
        if type(n)!=int or not 0<=n<=99:raise ValueError('Invalid quantity')
        if n and not eligible(p,D[k]):raise ValueError('Unavailable for your profile')
        new=u['cart'].copy()
        if a.get('replace_id'):new.pop(a['replace_id'])
        if n:new[k]=n
        else:new.pop(k,None)
        if sum(D[i]['price']*q for i,q in new.items())>p.budget:raise ValueError('Over budget')
        u.update(cart=new,preview=None)
        return cart(u)
    if action in ['preview_order','place_order']:
        c=cart(u)
        if not c['items'] or c['total']>p.budget or not all(eligible(p,d) for d in c['items']):raise ValueError('Cart unavailable')
        if action=='preview_order':
            key=secrets.token_urlsafe()
            u['preview']=(key,time.time()+300)
            return dict(**c,confirmation_id=key,extra_confirmation=c['total']>2000)
        v=u['preview']
        if not v or v[0]!=a['confirmation_id'] or time.time()>=v[1]:raise ValueError('Preview again')
        if c['total']>2000 and a.get('extra_confirmed') is not True:raise ValueError('Confirm high value order again')
        key=secrets.token_hex(8)
        u['orders'][key]=dict(**c,created=time.time(),order_id=key)
        u.update(cart={},preview=None)
        return dict(order_id=key,status='PLACED')
    if action in ['track_order','cancel_order']:
        o=u['orders'][a['order_id']]
        status='CANCELLED' if o.get('cancelled') else ['PLACED','ACCEPTED','PREPARING','OUT_FOR_DELIVERY','DELIVERED'][min(4,int((time.time()-o['created'])//15))]
        if action=='cancel_order':
            if status in ['DELIVERED','OUT_FOR_DELIVERY']:raise ValueError('Too late to cancel')
            o['cancelled']=True
            status='CANCELLED'
        return dict(o,status=status)
    raise ValueError('Unknown tool')

import os
from mcp.server.transport_security import TransportSecuritySettings
host=os.getenv('RENDER_EXTERNAL_HOSTNAME') or os.getenv('PUBLIC_HOST')
security=TransportSecuritySettings(enable_dns_rebinding_protection=True,allowed_hosts=['127.0.0.1:*','localhost:*']+([host] if host else []),allowed_origins=['http://localhost:*','http://127.0.0.1:*']+(['https://'+host] if host else []))
m=FastMCP('Twiggy',stateless_http=True,transport_security=security,json_response=True)
from typing_extensions import TypedDict
class Dish(TypedDict):
    id:str
    restaurant_id:str
    name:str
    price:int
    allergens:list[str]
    veg_type:str
    jain_friendly:bool
    spice_level:int
    prep_minutes:int
    rating:float
class Match(Dish):
    restaurant:str
    cuisine:str
    eta:int
class Results(TypedDict):
    items:list[Match]
class Line(Dish):
    quantity:int
class Bag(TypedDict):
    city:str
    budget:int
    total:int
    items:list[Line]
class Preview(Bag):
    confirmation_id:str
    extra_confirmation:bool
class Receipt(TypedDict):
    order_id:str
    status:str
class Tracking(Receipt,Bag):
    created:float
def run(action,args):
    req=m.get_context().request_context.request
    token=req.headers['authorization'][7:]
    if token in users:
        with lock:return execute(users[token],action,**args)
    def apply(state):
        state['profile']=Profile(**state['profile'])
        result=execute(state,action,**args)
        state['profile']=state['profile'].model_dump()
        return result
    return accounts.access(token,apply)
@m.tool()
def search_restaurants(query:str="", cuisine:str="", veg_only:bool=False, max_price:int=99999, min_rating:float=0, max_eta:int=999, min_spice:int=1)->Results:
    """search restaurants. Quantity sets absolute count, zero removes."""
    return run("search_restaurants",locals())
@m.tool()
def get_menu(restaurant_id:str)->Results:
    """get menu. Quantity sets absolute count, zero removes."""
    return run("get_menu",locals())
@m.tool()
def add_to_cart(dish_id:str, quantity:int=1, replace_id:str="")->Bag:
    """add to cart. Quantity sets absolute count, zero removes."""
    return run("add_to_cart",locals())
@m.tool()
def view_cart()->Bag:
    """view cart. Quantity sets absolute count, zero removes."""
    return run("view_cart",locals())
@m.tool()
def preview_order()->Preview:
    """preview order. Quantity sets absolute count, zero removes."""
    return run("preview_order",locals())
@m.tool()
def place_order(confirmation_id:str, extra_confirmed:bool=False)->Receipt:
    """place order. Quantity sets absolute count, zero removes."""
    return run("place_order",locals())
@m.tool()
def track_order(order_id:str)->Tracking:
    """track order. Quantity sets absolute count, zero removes."""
    return run("track_order",locals())
@m.tool()
def cancel_order(order_id:str)->Tracking:
    """cancel order. Quantity sets absolute count, zero removes."""
    return run("cancel_order",locals())

@m.custom_route('/api/eval/token',methods=['POST'])
async def token(req):
    try:return JSONResponse(dict(token=issue(Profile(**await req.json()))))
    except (ValueError,TypeError):return JSONResponse({'error':'Invalid profile'},400)

@m.custom_route('/',methods=['GET'])
async def home(req):return FileResponse(root/'index.html')

@m.custom_route('/api/account/{op}',methods=['POST'])
async def account(req):
    op=req.path_params['op']
    token=req.headers.get('authorization','')[7:]
    try:
        data=await req.json()
        if op=='logout':
            with accounts.database() as db:
                db.execute('DELETE FROM sessions WHERE digest=?',(accounts.digest(token),))
            return JSONResponse({})
        if op=='me':
            return JSONResponse(accounts.access(token,lambda s:dict(profile=s['profile'],orders=list(s['orders']))))
        if op not in ['register','login']:raise ValueError('Unknown operation')
        state=None
        if op=='register':
            profile=Profile(**data['profile'])
            if not profile.address.strip():raise ValueError('Enter a delivery address')
            state=users.pop(issue(profile))
            state['profile']=profile.model_dump()
        key=await asyncio.to_thread(accounts.authenticate,data['name'],data['password'],state)
        return JSONResponse(dict(token=key))
    except (KeyError,TypeError,AttributeError,ValidationError):
        return JSONResponse(dict(error='Invalid account details'),400)
    except ValueError as e:
        return JSONResponse(dict(error=str(e)),400)

import web
web.install(m,root,D,R)
from starlette.responses import StreamingResponse
@m.custom_route('/photos/{file}', methods=['GET'])
async def photo(req):
    name=req.path_params['file']
    if not name.endswith('.jpg') or not name[:-4].isalpha():return JSONResponse({},404)
    if not (root/'photos'/name).is_file():return JSONResponse({},404)
    return FileResponse(root/'photos'/name)

@m.custom_route('/events/{order}', methods=['GET'])
async def events(req):
    auth=req.headers.get('authorization','')
    if not auth.startswith('Bearer '):return JSONResponse({},401)
    key=auth[7:]
    def status():
        def read(u):return execute(u,'track_order',order_id=req.path_params['order'])['status']
        if key in users:return read(users[key])
        return accounts.access(key,read)
    try:first=status()
    except (ValueError,KeyError):return JSONResponse({},404)
    async def stream():
        current=first
        previous=None
        for _ in range(75):
            if current!=previous:
                yield 'data: '+current+'\n\n'
                previous=current
            if current in ('CANCELLED','DELIVERED'):break
            await asyncio.sleep(1)
            try:current=status()
            except (ValueError,KeyError):break
    return StreamingResponse(stream(),media_type='text/event-stream',headers={'Cache-Control':'no-cache','X-Accel-Buffering':'no'})
server=m.streamable_http_app()
async def app(scope,receive,send):
    if scope['type']=='http' and scope['path'].startswith('/mcp'):
        auth=dict(scope['headers']).get(b'authorization',b'').decode('latin1')
        if not auth.startswith('Bearer ') or (auth[7:] not in users and not accounts.valid(auth[7:])):
            return await JSONResponse({'error':'Unauthorized'},401)(scope,receive,send)
    await server(scope,receive,send)
