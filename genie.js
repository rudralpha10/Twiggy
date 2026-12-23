function makeGenie(call,interpret=async()=>'',lastOrder=''){
 let wanted=0,preview=null,second=false,last=lastOrder,limit=Infinity,pending=null
 async function review(){
  preview=await call('preview_order');second=false
  if(preview.total>limit){preview=null;return 'Above the requested budget. Please edit the bag.'}
  return preview.items.map(x=>x.quantity+' × '+x.name).join(', ')+'. ₹'+preview.total+'. Place this simulated order? Say yes or no.'
 }
 async function turn(raw){
  let s=raw.toLowerCase().replace(/[.!?।]+$/,'').trim()
  let only=s.match(/^(?:hello (?:jenny|genie),?\s*)?(?:i want|order|get me|i need)\s+(\d{1,2}|one|two|three|four|five)(?: portions?)?$/)
  if(only){wanted=Number(only[1])||['','one','two','three','four','five'].indexOf(only[1]);preview=null;pending=null;return 'Which dish would you like '+wanted+' portions of?'}
  if(/^(yes|confirm|haan|han|हाँ|हां|yes please)$/.test(s)){
   if(!preview)return 'Please review your bag first.'
   if(preview.extra_confirmation&&!second){second=true;return 'Over ₹2,000. Confirm ₹'+preview.total+' again?'}
   let id=preview.confirmation_id;preview=null
   let order=await call('place_order',{confirmation_id:id,extra_confirmed:second})
   last=order.order_id;limit=Infinity
   return 'Order placed. Say track order for updates.'
  }
  preview=null
  if(/^(no|nahi|stop)$/.test(s)){wanted=0;pending=null}
  if(/^(no|nahi|नहीं|stop)$/.test(s))return 'Checkout stopped. Your bag is unchanged.'
  if(/^(track|status|track order|cancel order|order status)$/.test(s)){
   if(!last)return 'Which order? Open Orders to select one.'
   return (await call(s==='cancel order'?'cancel_order':'track_order',{order_id:last})).status.replaceAll('_',' ')
  }
  let bag=await call('view_cart')
  if(/^(my usual|usual|order again|repeat order)$/.test(s)){
   if(!last||bag.items.length)return 'Start with an empty bag and one past order.'
   let past=await call('track_order',{order_id:last})
   if(past.status==='CANCELLED'||past.total>bag.budget)return 'That order is unavailable.'
   for(const d of past.items)await call('add_to_cart',{dish_id:d.id,quantity:d.quantity})
   return review()
  }
  if(s==='add alternative'&&pending){
   let {dish_id,quantity}=pending;pending=null
   await call('add_to_cart',{dish_id,quantity});return review()
  }
  pending=null
  if(/^(review|checkout|bag|view cart|check out)$/.test(s))return bag.items.length?review():'Your bag is empty.'
  if(/^(make it|change to|remove|दो कर दो)/.test(s)){
   if(bag.items.length!==1)return 'Which dish should I change?'
   let n=s.startsWith('remove')?0:/two|do |दो/.test(s)?2:/one/.test(s)?1:Number(s.match(/\d+/)?.[0])
   if(!Number.isInteger(n))return 'How many would you like?'
   let d=bag.items[0]
   if(n*d.price>limit)return 'That exceeds your requested budget.'
   await call('add_to_cart',{dish_id:d.id,quantity:n})
   return n?review():'Removed.'
  }
  if(/^(something nice|something|food|order|hi|hello)$/.test(s))return 'What dish or cuisine would you like?'
  if(/shellfish|prawn|egg fried rice/.test(s)&&/allergic/.test(s))return 'No matching dish within your preferences. Try another cuisine?'
  let extra=await interpret(s)
  s=(s+' '+extra).replace(/पनीर/g,'paneer').replace(/बिरयानी/g,'biryani').replace(/तीखा|teekha|tikha/g,'spicy').replace(/शाकाहारी/g,'veg')
  let amount=Number(s.match(/(?:under|below|within|budget)\s*₹?\s*(\d+)/)?.[1]||s.match(/(\d+)\s*(?:ke andar|से कम)/)?.[1]||Infinity)
  limit=bag.items.length?Math.min(limit,amount):amount
  let qty=Number(s.match(/\b(\d+)\s+(?:paneer|chicken|veg|egg|dosa)/)?.[1]||(/\btwo\b|\bdo paneer|दो पनीर/.test(s)?2:(wanted||1)))
  wanted=0
  let swap=/swap|replace|less spicy/.test(s)
  if(swap&&bag.items.length===1)qty=bag.items[0].quantity
  if(swap&&bag.items.length!==1)return 'Which dish should I replace?'
  let query=s.match(/paneer biryani|chicken biryani|egg fried rice|prawn curry|butter chicken|paneer butter masala|masala dosa|spice house \d+|biryani|paneer|dosa|chinese|dessert|noodles|thali|chicken|salad|brownie|pizza|burger|pasta|dal makhani|idli|rice|pav bhaji|vada pav|gulab jamun|chole bhature|manchurian/)?.[0]||''
  let exclusions=['egg','dairy','peanut','soy','gluten','shellfish','tree_nut'].filter(x=>new RegExp('(?:no |without |allergic to |avoid |free of )'+x+'|'+x+'[- ]free').test(s))
  if(!query&&!/spicy|jain|veg|lunch|dinner|breakfast|under|swap|replace/.test(s))return 'Which dish or cuisine should I look for?'
  if(qty<1||qty>99)return 'How many servings, between 1 and 99?'
  let max=Math.floor((Math.min(bag.budget,limit)-(swap?0:bag.total))/qty)
  if(max<1)return 'That exceeds your budget.'
  let result=await call('search_restaurants',{query,veg_only:/\bveg(etarian)?\b|jain/.test(s),min_spice:!swap&&s.includes('spicy')?4:1,max_price:Math.min(99999,max),max_eta:Number(s.match(/(\d+)\s*min/)?.[1]||999)})
  let d=result.items.find(x=>(!s.includes('jain')||x.jain_friendly)&&!exclusions.some(a=>x.allergens.includes(a)||x.veg_type===a)&&(!swap||x.spice_level<bag.items[0].spice_level))
  if(!d){
   if(!query||/prawn|egg fried rice/.test(query)||swap||bag.items.length||exclusions.length)return 'No matching dish within your preferences. Try another cuisine?'
   let alt=(await call('search_restaurants',{query:query.includes('chicken')?'chicken':'',max_price:Math.min(99999,max),veg_only:/vegetarian|jain/.test(s)})).items.find(x=>!s.includes('jain')||x.jain_friendly)
   if(!alt)return 'No matching dish within your preferences. Try another cuisine?'
   pending={dish_id:alt.id,quantity:qty}
   return 'I couldn’t find '+qty+' × '+query+' in '+(bag.city||'this city')+' within ₹'+Math.min(bag.budget,limit)+' total. '+alt.restaurant+' has '+qty+' × '+alt.name+' for ₹'+qty*alt.price+'. Say “add alternative” to review it.'
  }
  
  await call('add_to_cart',{dish_id:d.id,...(swap?{replace_id:bag.items[0].id}:{}),quantity:qty+(swap?0:bag.items.find(x=>x.id===d.id)?.quantity||0)})
  return d.restaurant+', about '+d.eta+' minutes. '+await review()
 }
 return {turn,review,reset(){wanted=0;pending=null;preview=null;second=false;limit=Infinity}}
}
if(typeof module!=='undefined')module.exports=makeGenie
