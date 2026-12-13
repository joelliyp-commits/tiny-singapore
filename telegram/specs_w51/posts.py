import json, re
RAW="https://raw.githubusercontent.com/joelliyp-commits/tiny-singapore/main/telegram/cards/"
POSTS = [
dict(id="2026-12-14_1", slot="2026-12-14 11:00", style="video", media=[RAW+"2026-12-14_1.mp4"],
 url="https://sg.news.yahoo.com/hdb-launch-20-000-bto-071519914.html",
 hook="HDB plans about 20,000 BTO flats in 2027. Should you still buy resale, or wait?",
 body="""Many families hear "more BTO" and assume resale prices must fall.

What HDB announced on 10 December: about 20,000 BTO flats across three exercises in 2027. About 3,800 will have waiting times under three years, and about 7,400 are 2 room Flexi flats, a record for one year. February alone brings about 4,300 BTO flats in Bishan, Toa Payoh, Tampines and Tengah, plus about 5,000 SBF flats.

The insight: most new flats still take years to complete. If you need a home soon, resale is likely still the faster route. For sellers, about 18,900 flats are expected to reach MOP in 2027, so buyers will have more to compare.

Applying in February? HDB suggests sending your HFE documents by 15 December.

Not sure whether to ballot, buy resale or sell first? Send me your situation and I will map out both routes."""),
dict(id="2026-12-15_1", slot="2026-12-15 11:00", style="timeline", media=[RAW+"2026-12-15_1.png"],
 url="https://www.asiaone.com/singapore/young-couple-win-court-order-force-sale-145m-hdb-flat-after-sellers-wife-refuses-consent",
 hook="A couple had to go to court to buy their 1.45 million dollar flat. Could your sale stall the same way?",
 body="""Many sellers think only the owners on the title must agree.

What happened: an owner granted an option in January and the buyers exercised it in February. His wife, an essential occupier, would not sign HDB's spousal consent form, so HDB cancelled the resale in June. On 11 December, the High Court ordered him to complete the sale and pay 8% a year late interest from 19 May. The court could not order his wife to sign, so the deal may still depend on HDB.

The insight: a signed option binds the seller, but HDB still needs every required consent.

Selling? Get everyone in the household on board before you grant an option. Buying? Ask early who must sign.

Send me your household setup and I will walk you through who must sign, and when."""),
dict(id="2026-12-17_1", slot="2026-12-17 11:00", style="carousel", media=[RAW+f"2026-12-17_1_{i}.png" for i in range(1,5)],
 url="https://www.ura.gov.sg/guidelines/circulars/coh26-03/",
 hook="Buying a new launch in 2027? New buyer protections start on 31 December.",
 body="""Many buyers sign at the showflat and only see what the unit looks like at handover.

What changes for projects launched from 31 December: plans must show where the air con condensers, refuse chute chambers and ventilation shafts sit. Developers must build to the plans shown before you pay the booking fee, and most later changes need your consent. Their CONQUAS track record must be disclosed upfront. Your defects period and maintenance fees start 35 days after the TOP notice, up from 15 days, unless you collect the keys earlier. If a major plan change leads you to cancel, costs such as loan charges and legal fees are reimbursed, capped at 5% of the price.

The insight: fewer surprises, but it still will not pick the right unit for you.

Comparing 2027 launches? Send me your shortlist and I will go through the plans with you."""),
]
rows=[]
for p in POSTS:
    full=p['hook']+"\n\n"+p['body']
    n=len(full.split()); bad=re.findall(r'[‐-―]|(?<=\w)-(?=\w)| - ',full)
    print(p['id'],n,'words',bad)
    text="<b>"+p['hook']+"</b>\n\n"+p['body']
    text=text.replace("&","&amp;")
    rows.append([p['id'],"approved","\n".join(p['media']),text,p['url'],"","",p['style'],"",p['slot']])
json.dump(rows,open('rows.json','w'),ensure_ascii=False,indent=1)
