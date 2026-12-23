from app import *
from starlette.testclient import TestClient
def test_flow():
    with TestClient(app,base_url="http://localhost:8000") as c:
        assert c.post('/mcp').status_code==401
        def user():return c.post('/api/eval/token',json=dict(city='Bengaluru',diet='veg',budget=500,allergens=['peanut'])).json()['token']
        t=user()
        def call(name,other=None,fail=False,**args):
            res=c.post('/mcp',headers={'Authorization':'Bearer '+(other or t),'Accept':'application/json, text/event-stream'},json=dict(jsonrpc='2.0',id=1,method='tools/call',params=dict(name=name,arguments=args))).json()['result']
            assert res['isError']==fail,res
            return res.get('structuredContent')
        assert call('search_restaurants')['items']
        assert call('get_menu',restaurant_id='R001')['items']
        call('add_to_cart',dish_id='D0002',fail=True)
        call('add_to_cart',dish_id='D0001')
        assert call('view_cart',other=user())['total']==0
        call('place_order',confirmation_id='bad',fail=True)
        cid=call('preview_order')['confirmation_id']
        oid=call('place_order',confirmation_id=cid)['order_id']
        call('place_order',confirmation_id=cid,fail=True)
        assert call('track_order',order_id=oid)['status']=='PLACED'
        assert call('cancel_order',order_id=oid)['status']=='CANCELLED'
if __name__=='__main__':test_flow()
def checks():
    u=users[issue(Profile(city='Bengaluru',diet='veg',allergens=['peanut'],budget=500))]
    def reject(action='add_to_cart',**args):
        try:execute(u,action,**args)
        except ValueError:return
        raise AssertionError(args)
    for d in D.values():
        if 'peanut' in d['allergens'] or not R[d['restaurant_id']]['is_open']:reject(dish_id=d['id'])
    reject(dish_id='D0001',quantity=2)
    execute(u,'add_to_cart',dish_id='D0001')
    key=execute(u,'preview_order')['confirmation_id']
    u['preview']=(key,0)
    reject('place_order',confirmation_id=key)
    u['profile'].budget=3000
    execute(u,'add_to_cart',dish_id='D0001',quantity=6)
    key=execute(u,'preview_order')['confirmation_id']
    reject('place_order',confirmation_id=key)
    execute(u,'place_order',confirmation_id=key,extra_confirmed=True)
if __name__=='__main__':checks();print('PASS')
