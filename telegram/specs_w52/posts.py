import json, re
RAW="https://raw.githubusercontent.com/joelliyp-commits/tiny-singapore/main/telegram/cards/"
POSTS = [
dict(id="2026-12-21_1", slot="2026-12-21 11:00", style="table", media=[RAW+"2026-12-21_1.png"],
 url="https://stackedhomes.com/closing-of-admiralty-walk-ec-site-tender/",
 hook="Only one developer bid for the Admiralty Walk EC site, at about half October's land price. What does that tell EC buyers?",
 body="""Many buyers see a low land bid and expect a cheap EC to follow.

What happened: the Sembawang site closed on 17 December with a single bid of about $208 million, or about $428 psf ppr, for roughly 450 homes. In October, a Canberra Drive EC site drew 13 bids at $825 psf ppr. That is about 48% lower, and the first sole EC bid since 2001.

The insight: developers are pricing each location on its own demand, not on the last record. Land is only one part of the final price, and this site has not been awarded yet.

Planning an EC in 2027? Look at location and timing first, then price.

Send me your household income and the towns you are open to, and I will show you which ECs fit."""),
dict(id="2026-12-22_1", slot="2026-12-22 11:00", style="video", media=[RAW+"2026-12-22_1.mp4"],
 url="https://www.99.co/singapore/insider/november-2026-developers-sales/",
 hook="Developers sold 388 new homes in November without a single new launch. What does that say about demand?",
 body="""Many buyers see the drop from October and assume the market is cooling.

What happened: November had no new launches, yet buyers still took 388 new private homes, about 19% more than November last year. October's 1,716 came mostly from big launches, and two projects alone made up 162 of November's sales. From January to November, 7,441 new homes were sold, more than the roughly 6,800 put on sale.

The insight: buyers are still absorbing what is already on the market. When sales keep pace with supply, the choice of good stacks in existing projects usually gets thinner.

So a quiet month is a good time to compare what is left, not to switch off.

Send me your budget and preferred area, and I will show you which projects still have units worth a look."""),
dict(id="2026-12-23_1", slot="2026-12-23 11:00", style="card", media=[RAW+"2026-12-23_1.png"],
 url="https://www.cpf.gov.sg/member/infohub/news/news-releases/cpf-interest-rates-from-1-january-to-31-march-2027-and-basic-healthcare-sum-for-2027",
 hook="Your HDB loan rate stays at 2.6% until March 2027. Stay on it, or look at a bank loan?",
 body="""Many owners see the rate hold and stop thinking about their loan.

What was announced on 15 December: the CPF Ordinary Account rate stays at its 2.5% floor from 1 January to 31 March 2027, because the bank rates it tracks are still lower. The HDB concessionary loan rate, set 0.1% above it, stays at 2.6%.

The insight: the HDB loan is steady and predictable. A bank loan can cost less when market rates are low, but it moves with the market, and the switch is a decision you should treat as long term.

The right choice depends on your outstanding loan, your remaining tenure and how much rate movement you are comfortable with.

Send me your loan balance and tenure, and I will compare both routes for you."""),
dict(id="2026-12-26_1", slot="2026-12-26 11:00", style="checklist", media=[RAW+"2026-12-26_1.png"],
 url="https://littlebigreddot.com/?p=25310",
 hook="Own a condo that is 40 years or older? The en bloc bar is coming down to 70%.",
 body="""Many owners of older condos assume an en bloc needs 80% of owners to agree.

What Parliament passed on 8 September: developments aged 40 to 59 years will need 70%, and those 60 years and above will need 65%. Younger developments stay at 80% or 90%. Owners also get more safeguards. At least 35% must sign just to start, the signing window shortens from 12 months to 6, and a failed attempt means a 3 year wait instead of 2.

The insight: a lower bar makes an attempt more likely, not a sale certain. Price expectations and developer demand still decide the outcome.

Holding an older unit? Plan on what you can control, not on an en bloc that may not happen.

Send me your development and its age, and I will walk you through where you stand."""),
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
json.dump(POSTS,open('posts.json','w'),ensure_ascii=False,indent=1)
