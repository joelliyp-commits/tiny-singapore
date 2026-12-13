import json
S = {
"2026-12-14_1": {"style":"table","video":True,"tag":"HDB · BTO PLAN 2027","hook":"About <em>20,000 BTO flats</em> planned for 2027",
 "columns":["2027 BTO plan","About"],"highlight_col":1,
 "rows":[["BTO flats across 3 exercises","20,000"],["Waiting time under 3 years","3,800"],["2 room Flexi flats","7,400"],["February: BTO flats","4,300"],["February: SBF flats","5,000"]],
 "take":"February towns: Bishan, Toa Payoh, Tampines and Tengah.","sources":"Sources: HDB via EdgeProp, Mothership, 99.co (Dec 2026)"},
"2026-12-15_1": {"style":"timeline","tag":"HDB RESALE · OPTION TO PURCHASE","hook":"Option signed. <em>Spouse would not.</em>",
 "steps":[{"when":"January 2026","what":"Owner grants the buyers an option to purchase"},{"when":"February","what":"Buyers exercise the option"},{"when":"June","what":"HDB cancels the resale: spousal consent not signed","on":True},{"when":"11 December","what":"High Court orders the sale to complete, with 8% a year late interest","on":True}],
 "take":"The court could not make the spouse sign. Sort out every consent before you grant an option.","sources":"Sources: The Straits Times via AsiaOne, 8world (Dec 2026)"},
"2026-12-17_1": {"style":"carousel","tag":"NEW LAUNCH RULES · 31 DEC 2026","sources":"Sources: URA circular, Allen & Gledhill, Little Big Red Dot","slides":[
 {"style":"card","hook":"New launch buyer protections <em>from 31 December</em>","stats":[{"num":"35 days","dir":"gold","label":"After the TOP notice before<br>defects period and fees start"},{"num":"5%","dir":"up","label":"Cap on costs refunded if a<br>plan change ends your purchase"}],"take":"For projects launched from 31 Dec 2026. The current start is 15 days."},
 {"style":"checklist","hook":"What you will see <em>before you pay</em>","items":["Air con condensers<small>Location and number shown on floor plans</small>","Refuse chute and ventilation shafts<small>Marked on the site plan</small>","CONQUAS track record<small>In the brochure, website and disclosure form</small>","Build to the plans shown<small>Most changes after sale need your consent</small>"]},
 {"style":"text","hook":"What this means <em>for buyers</em>","paras":["Fewer surprises between the showflat and handover.","More time to inspect before maintenance fees and the defects clock start.","Better information does not pick the right unit for you. Price, stack and exit still decide your outcome."]},
 {"style":"text","hook":"More information. <em>Same need to choose well.</em>","paras":["Comparing new launches for 2027?","Send me your shortlist and I will go through the plans with you."]}]},
}
for k,v in S.items(): json.dump(v,open(k+'.json','w'),ensure_ascii=False)
