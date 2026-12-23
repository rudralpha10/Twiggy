"""Exercise a running server using the official MCP client."""
import asyncio,os,httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

if os.getenv("BASE_URL","http://127.0.0.1:8000").startswith("http://127.0.0.1:"):
    for key in list(os.environ):
        if key.lower().endswith("_proxy"):os.environ.pop(key)
async def test():
    base=os.getenv('BASE_URL','http://127.0.0.1:8000')
    async with httpx.AsyncClient() as client:
        token=(await client.post(base+'/api/eval/token',json=dict(city='Delhi',diet='veg',budget=500,allergens=['peanut']))).json()['token']
    async with streamablehttp_client(base+'/mcp',headers={'Authorization':'Bearer '+token}) as (reader,writer,_):
        async with ClientSession(reader,writer) as session:
            await session.initialize()
            tools=(await session.list_tools()).tools
            assert len(tools)==8 and all(t.outputSchema for t in tools)
            async def call(name,**args):
                result=await session.call_tool(name,args)
                assert not result.isError,result.content
                return result.structuredContent
            d=(await call('search_restaurants',max_price=300,min_spice=4))['items'][0]
            await call('get_menu',restaurant_id=d['restaurant_id'])
            await call('add_to_cart',dish_id=d['id'])
            assert (await call('view_cart'))['total']==d['price']
            cid=(await call('preview_order'))['confirmation_id']
            order=(await call('place_order',confirmation_id=cid))['order_id']
            assert (await call('track_order',order_id=order))['status']=='PLACED'
            assert (await call('cancel_order',order_id=order))['status']=='CANCELLED'
            print('Official MCP client: all eight tools passed')
asyncio.run(test())
