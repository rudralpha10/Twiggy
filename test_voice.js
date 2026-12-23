const make=require('./genie'),assert=require('node:assert/strict')
let placed=0,cart=[],calls=[]
async function tool(name,args){
 calls.push(name)
 switch(name){
 case 'view_cart':return {items:cart,total:cart.length?cart[0].quantity*1100:0,budget:3000}
 case 'search_restaurants':return {items:[{id:'D1',name:'Paneer',restaurant:'Test',eta:20,price:1100,allergens:[]}]}
 case 'add_to_cart':cart=[{id:'D1',name:'Paneer',price:1100,quantity:args.quantity}];return
 case 'preview_order':return {items:cart,total:cart[0].quantity*1100,confirmation_id:'abc',extra_confirmation:cart[0].quantity>1}
 case 'place_order':assert.equal(args.confirmation_id,'abc');assert.ok(args.extra_confirmed);placed++;return {order_id:'o'}
 }}
;(async()=>{
let a=make(tool)
await a.turn('yes');assert.equal(placed,0)
await a.turn('Paneer');await a.turn('No');await a.turn('yes');assert.equal(placed,0)
await a.turn('make it two');await a.turn('yes');assert.equal(placed,0)
await a.turn('हाँ');assert.equal(placed,1)
await a.turn('yes');assert.equal(placed,1)
console.log('Confirmation transcript checks passed')
})()
