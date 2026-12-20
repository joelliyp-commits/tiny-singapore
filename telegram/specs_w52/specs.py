import json
S = {
"2026-12-21_1": {"style":"table","tag":"EC LAND · ADMIRALTY WALK","hook":"One bid. <em>About half</em> October's land price.",
 "columns":["Tender","Admiralty Walk","Canberra Drive"],"highlight_col":1,
 "rows":[["Closed","Dec 2026","Oct 2026"],["Bids","1","13"],["Land price","$428 psf ppr","$825 psf ppr"],["Est. homes","About 450","About 185"]],
 "take":"About 48% lower. Developers are pricing each location on its own demand.","sources":"Sources: Stacked Homes, Little Big Red Dot (Dec 2026)"},
"2026-12-22_1": {"style":"chart","video":True,"tag":"NEW HOMES · NOVEMBER 2026","hook":"<em>388 new homes</em> sold with zero launches",
 "chart":{"type":"bar","labels":["Nov 2025","Oct 2026","Nov 2026"],"series":[{"name":"New private homes sold by developers (excl. ECs)","values":[325,1716,388]}],"dp":0,"highlight":2,"labelAll":True,"min":0},
 "take":"Jan to Nov: 7,441 sold, more than the roughly 6,800 launched.","sources":"Sources: URA data via 99.co, Huttons, Propwise (Dec 2026)"},
"2026-12-23_1": {"style":"card","tag":"HOME LOANS · JAN TO MAR 2027","hook":"HDB loan rate <em>stays at 2.6%</em>",
 "stats":[{"num":"2.6%","dir":"gold","label":"HDB concessionary loan rate<br>1 Jan to 31 Mar 2027"},{"num":"2.5%","dir":"gold","label":"CPF Ordinary Account rate<br>held at its floor"}],
 "take":"Steady and predictable. Compare it with bank packages on your own loan size.","sources":"Sources: CPF Board (15 Dec 2026), Malay Mail"},
"2026-12-24_1": {"style":"timeline","tag":"HDB RESALE · OPTION TO PURCHASE","hook":"Option signed. <em>Spouse would not.</em>",
 "steps":[{"when":"January 2026","what":"Owner grants the buyers an option to purchase"},{"when":"February","what":"Buyers exercise the option"},{"when":"June","what":"HDB cancels the resale: spousal consent not signed","on":True},{"when":"11 December","what":"High Court orders the sale to complete, with 8% a year late interest","on":True}],
 "take":"The court could not make the spouse sign. Sort out every consent before you grant an option.","sources":"Sources: The Straits Times via AsiaOne, 8world (Dec 2026)"},
"2026-12-26_1": {"style":"checklist","tag":"OLDER CONDOS · EN BLOC RULES","hook":"Older condo? <em>A lower en bloc bar</em>",
 "items":["40 to 59 years: 70%<small>Down from 80% of owners</small>","60 years and above: 65%<small>Under 40 years stays at 80% or 90%</small>","35% to start<small>Needed just to begin the process</small>","6 months to sign<small>Down from 12. A failed try: 3 year wait</small>"],
 "take":"A lower bar makes a sale more likely, not certain.","sources":"Sources: Little Big Red Dot, Allen & Gledhill"},
}
for k,v in S.items(): json.dump(v,open(k+'.json','w'),ensure_ascii=False)
