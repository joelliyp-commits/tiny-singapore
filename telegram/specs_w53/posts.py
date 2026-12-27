import json, re
RAW="https://raw.githubusercontent.com/joelliyp-commits/tiny-singapore/main/telegram/cards/"
POSTS = [
dict(id="2026-12-28_1", slot="2026-12-28 11:00", style="map", media=[RAW+"2026-12-28_1.png"],
 url="https://www.lta.gov.sg/content/ltagov/en/newsroom/2026/11/news-releases/tel5-dtl3e-passenger-service-26-dec-2026.html",
 hook="Three new MRT stations opened in the east on 26 December. Will homes nearby jump in value now?",
 body="""Many owners expect nearby prices to jump the day the trains start running.

What happened: Bedok South, Sungei Bedok and Xilin stations opened on 26 December. Sungei Bedok links the Thomson East Coast Line and the Downtown Line. LTA says over 240,000 households now live within a 10 minute walk of a Thomson East Coast Line station, and over 220,000 for the Downtown Line extension.

The insight: by opening day, much of the MRT premium is usually already in the price. It tends to build when a line is announced and built. What opening day adds is daily convenience, which supports rental and resale demand over time.

Living near these stations? Look at what your home offers beyond the MRT.

Send me your block or project, and I will show you how nearby homes have priced in the line."""),
dict(id="2026-12-29_1", slot="2026-12-29 11:00", style="chart", media=[RAW+"2026-12-29_1.png"],
 url="https://www.edgeprop.sg/property-news/higher-mortgage-rates-unlikely-dampen-demand-2027-new-launches-say-brokers",
 hook="Home loan rates have crept up since June. Fix now, or stay floating into 2027?",
 body="""Many owners only look at their rate when the bank letter arrives.

What happened: 3 month compounded SORA, which most floating loans track, rose from about 1.07% in June to about 1.42% in early December. The US Fed raised rates again on 9 December. Two year fixed packages have moved up too, from about 1.45% in June for larger loans.

The insight: the gap between fixed and floating has narrowed. The real question is not where rates go next. It is how much a further move would cost you each month, and when your lock in ends.

Fix or float is a decision on your loan size, your lock in date and your comfort with change, not on headlines.

Send me your loan balance, current rate and lock in end date, and I will run both options for you."""),
dict(id="2026-12-30_1", slot="2026-12-30 11:00", style="video", media=[RAW+"2026-12-30_1.mp4"],
 url="https://www.edgeprop.sg/property-news/supply-onslaught-weigh-hdb-resale-market-2027-cash-rich-buyers-support-prices",
 hook="About 18,900 HDB flats reach their MOP in 2027. Planning to sell yours?",
 body="""Many owners plan their sale around their own MOP date, and forget that thousands of others reach it at the same time.

What the numbers show: about 6,970 flats reached their five year MOP in 2025, and about 13,500 in 2026. Analysts expect about 18,900 in 2027, roughly 40% more than this year. HDB resale prices have edged down slightly over 2026.

The insight: when more flats come up for sale, buyers usually get more choice and more room to negotiate. The effect tends to be strongest in estates where many blocks reach MOP together.

Selling in 2027? Check how many flats near you reach MOP around the same time, then plan your timing and price around it.

Send me your block and flat type, and I will show you what your 2027 competition looks like."""),
dict(id="2026-12-31_1", slot="2026-12-31 11:00", style="table", media=[RAW+"2026-12-31_1.png"],
 url="https://www.srx.com.sg/research/65901/condo-transaction-volume-continues-to-decline-in-november-2026",
 hook="Condo resale prices dipped 0.6% in November. A turning point, or just one month?",
 body="""Many buyers see one soft month and expect prices to keep sliding.

What the data shows: about 913 condos were resold in November, 4.6% fewer than in October. Overall resale prices dipped 0.6% from October, but are still 2.3% higher than a year ago. The dip came from the prime districts, down 3.7%. City fringe prices rose 0.3% and suburban prices rose 1.2%.

The insight: one month in one region is rarely a trend. Prime prices can swing on a handful of large deals, while suburban demand has held steady.

Buying in 2027? Judge the project and the unit, not the monthly headline.

Send me the area you are looking at, and I will pull the latest resale prices for you."""),
dict(id="2027-01-01_1", slot="2027-01-01 11:00", style="carousel", media=[RAW+f"2027-01-01_1_{i}.png" for i in range(1,5)],
 url="https://www.edgeprop.sg/property-news/singapore-2027-residential-outlook-which-launches-will-be-next-blockbusters",
 hook="About 30 new projects could launch in 2027. Should you wait for more choice?",
 body="""Many buyers hear "more launches" and assume prices must soften.

What analysts expect: around 30 projects in 2027, roughly double the new homes launched in 2026, which came to about 6,800. Five of them are ECs, with nearly 2,000 homes. More than half of the new supply is in the suburbs, and price forecasts for 2027 are for gentle growth of about 2% to 4%.

The insight: more launches mean more choice, not automatic discounts. Several of these sites were bought at record land prices, and new launches usually price off their land cost.

So waiting buys you options, not a lower price. Shortlist early, and compare each launch with resale homes nearby.

Send me your budget and preferred area, and I will map out which 2027 launches fit you."""),
dict(id="2027-01-02_1", slot="2027-01-02 11:00", style="mythfact", media=[RAW+"2027-01-02_1.png"],
 url="https://www.srx.com.sg/research/65891/condo-and-hdb-rental-volumes-continue-to-decline-as-prices-rise-in-november-2026",
 hook="Fewer condos were rented out in November. Does that mean rents are falling?",
 body="""Many landlords see fewer rental deals and think about cutting their asking rent.

What the data shows: about 5,422 condos were leased in November, 11.9% fewer than in October. Yet condo rents rose 0.2% over the month and are 2.9% higher than a year ago. HDB rents rose 0.3% over the month and 1.9% over the year.

The insight: fewer deals can simply mean fewer tenants moving that month. Rents holding up while volume dips usually points to a steady market, not a weak one.

Renting out a unit? Price it on recent leases in your own project, not on a monthly volume headline.

Send me your project and unit size, and I will show you what similar units are renting for."""),
dict(id="2027-01-02_2_tip_T18", slot="2027-01-02 15:00", style="checklist", media=[RAW+"2027-01-02_2.png"],
 url="",
 hook="Thinking of upgrading in 2027 but wary of a bigger loan? An upgrade does not always cost more.",
 body="""Most owners picture an upgrade as one thing: a bigger home at a bigger price.

There are at least four ways to upgrade at about the same budget.
1. Bigger: more space for the same money, often a little further out.
2. More central: a smaller home closer to town, with a wider pool of future buyers.
3. Freehold: a different tenure, for owners who plan to hold for a very long time.
4. Younger lease: from an older home to a newer one. This is the one most people overlook.

Each one trades something for something.

Whether this works for you depends on what your current home can sell for, and which of the four matters most to your family.

Planning a move? Send me your current home and budget, and I will show you which upgrade fits."""),
]
rows=[]
for p in POSTS:
    full=p['hook']+"\n\n"+p['body']
    n=len(full.split()); bad=re.findall(r'[‐-―]|(?<=\w)-(?=\w)| - ',full)
    print(p['id'],n,'words',bad)
    text=("<b>"+p['hook']+"</b>\n\n"+p['body']).replace("&","&amp;")
    rows.append([p['id'],"approved","\n".join(p['media']),text,p['url'],"","",p['style'],"",p['slot']])
json.dump(rows,open('rows.json','w'),ensure_ascii=False,indent=1)
json.dump(POSTS,open('posts.json','w'),ensure_ascii=False,indent=1)
