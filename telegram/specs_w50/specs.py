import json
S = {
"2026-12-10_1": {"style":"carousel","tag":"MARKET UPDATE · LAND SALES","sources":"Sources: URA, EdgeProp, AsiaOne (2 Dec 2026)","slides":[
 {"style":"card","hook":"Land for <em>4,760 new private homes</em> in the first half of 2027","stats":[{"num":"4,760","dir":"gold","label":"Homes on the Confirmed List<br>incl. 650 EC units"},{"num":"9,200","dir":"up","label":"Including the Reserve List,<br>same as 2H2026"}],"take":"About 50% above the 2021 to 2023 average of about 3,190 per programme."},
 {"style":"table","hook":"The biggest sites <em>on the list</em>","columns":["Site","About","Tender"],"highlight_col":1,
  "rows":[["Chuan Grove","930 homes","Mar 2027"],["Brickland Close","870 homes","Jun 2027"],["Upper Changi Link (EC)","650 homes","1H 2027"],["Jalan Tembusu","615 homes","Apr 2027"]],"take":"10 sites in total, from January to June 2027."},
 {"style":"text","hook":"What this means <em>for buyers</em>","paras":["About 63,000 private homes are in the pipeline over the next 4 to 5 years.","More than 34,000 unsold units could be released for sale in the next two years.","Steady supply means more choice. Developers price with that in mind."]},
 {"style":"text","hook":"More choice. <em>Same need to choose well.</em>","paras":["Whether a 2027 launch fits you depends on your budget, your timeline and who will buy from you later.","Send me the area you are eyeing. I will show you what is coming nearby."]}]},
"2026-12-11_1": {"style":"card","tag":"MARKET UPDATE · HDB RESALE","hook":"HDB resale prices up, <em>sales down a fourth month</em>",
 "stats":[{"num":"+0.6%","dir":"up","label":"HDB resale prices<br>November vs October"},{"num":"2,063","dir":"down","label":"Flats resold in November,<br>5.3% fewer than October"}],
 "take":"201 flats sold for $1M or more, down from 238.","sources":"Sources: SRX, 99.co, AsiaOne"},
"2026-12-12_1": {"style":"checklist","tag":"HDB RULES · JUMBO FLATS","hook":"New jumbo flat rules: <em>what to check</em>",
 "items":["114 sqm or bigger?<small>From 1 Dec, the buyer needs at least 5 related people</small>","Under 114 sqm?<small>The buyer needs at least 2 related people</small>","Bought before 1 Dec?<small>You can still sell to today's pool of buyers</small>","Buying from now on?<small>Your own buyer later must meet the new rule</small>"],
 "take":"About 2,600 jumbo flats exist islandwide.","sources":"Sources: HDB via 99.co, Mothership, Stacked"},
}
for k,v in S.items(): json.dump(v,open(k+'.json','w'),ensure_ascii=False)
