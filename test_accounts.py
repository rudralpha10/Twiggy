import tempfile, os
from app import app
from starlette.testclient import TestClient
with tempfile.TemporaryDirectory() as tmp:
    os.environ['TWIGGY_DB']=tmp+'/test.sqlite'
    def account(op,t='',**data):
        return c.post('/api/account/'+op,json=data,headers={'Authorization':'Bearer '+t})
    def tool(t,name,**args):
        return c.post('/mcp',headers={'Authorization':'Bearer '+t,'Accept':'application/json, text/event-stream'},json=dict(jsonrpc='2.0',id=1,method='tools/call',params=dict(name=name,arguments=args)))
    login=dict(name='test',password='only-for-tests')
    profile=dict(address='Demo',city='Bengaluru',diet='veg')
    with TestClient(app,base_url='http://localhost:8000') as c:
        t=account('register',profile=profile,**login).json()['token']
        assert account('register',profile=profile,**login).status_code==400
        assert account('login',name='test',password='wrong-password').status_code==400
        assert tool(t,'add_to_cart',dish_id='D0001').json()['result']['structuredContent']['total']==343
        account('logout',t)
        assert tool(t,'view_cart').status_code==401
        # Reopen saved account through a fresh login.
        t=account('login',**login).json()['token']
        assert tool(t,'view_cart').json()['result']['structuredContent']['total']==343
        key=tool(t,'preview_order').json()['result']['structuredContent']['confirmation_id']
        oid=tool(t,'place_order',confirmation_id=key).json()['result']['structuredContent']['order_id']
        assert oid in account('me',t).json()['orders']
        print('PASS')
