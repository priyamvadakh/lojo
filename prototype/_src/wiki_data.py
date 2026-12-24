# Oslo's wiki (LOJ-170). The Knowledge › Wiki page shows it in the Oslo workspace, and the
# Help Center reads its Article and FAQ views (DES-6). Sample content, written from osloinsurance.pet.
WIKI_OSLO_JS = r"""
// ---------- Oslo's wiki: pages, sections and their state. 'ok' = published, 'next' = approved and waiting to publish
const WK_OSLO = [
  {id:'plans', group:'Your plan', title:'Plans and cover', sum:'What Oslo covers for cats and dogs, and how the plans differ.', demand:540, upd:'18 Dec', links:['start','vets'], sections:[
    {id:'op1', title:'What is covered', state:'ok', text:'Accidents and illnesses, vet visits, surgery, medicines and hospital stays. Some plans add acupuncture and chiropractic care.', src:['Policy wording 2026','Website › Plans'], asked:231},
    {id:'op2', title:'Pre-existing conditions', state:'ok', text:'Curable pre-existing conditions are covered once your pet has been treatment-free for 12 months, for example ear infections or urinary tract infections.', src:['Policy wording 2026','Website › Plans'], asked:164, fixed:true},
    {id:'op3', title:'Waiting periods', state:'rev', reason:'Sources disagree', text:'Illness cover starts after a 14-day waiting period. Accidents are covered from the first day.', src:['Policy wording 2026','Agent replies, Dec'], asked:88}
  ]},
  {id:'start', group:'Your plan', title:'When cover starts', sum:'The start date of your policy and how to see the policy before you buy.', demand:212, upd:'12 Dec', links:['plans','pay'], sections:[
    {id:'os1', title:'Start date', state:'ok', text:'Your policy starts the day after you pay the first premium. See <a class="wl" data-page="plans">Plans and cover</a> for what is covered.', src:['Policy wording 2026','Agent replies, Dec'], asked:140},
    {id:'os2', title:'A sample of the policy', state:'ok', text:'You can ask for a sample of the policy before you buy. The team sends it by email the same day.', src:['Website › FAQ'], media:[{kind:'PDF',title:'Sample policy'}], asked:72}
  ]},
  {id:'claim', group:'Claims', title:'Making a claim', sum:'How to send a claim, how long it takes and how you get paid.', demand:610, upd:'20 Dec', links:['vets','pay'], sections:[
    {id:'oc1', title:'How to claim', state:'ok', text:'Pay the vet, then send a photo of the paid bill through the Oslo app. Add your pet’s name and the reason for the visit.', src:['Claims SOP','Website › Claims'], media:[{kind:'Video',title:'How to send a claim (1 min)'}], asked:298},
    {id:'oc2', title:'How long it takes', state:'ok', text:'Most claims close in 3 working days. Follow the status in the app. You are paid by bank transfer.', src:['Website › Home','Claims SOP'], asked:221},
    {id:'oc3', title:'Missing documents', state:'gap', text:'', asked:91, voices:['they asked me for another invoice','what if I lost the receipt from the vet']}
  ]},
  {id:'vets', group:'Vets and care', title:'Choosing a vet', sum:'Which vets you can visit and what yearly care is included.', demand:301, upd:'9 Dec', links:['claim','plans'], sections:[
    {id:'ov1', title:'Any licensed vet', state:'ok', text:'You can visit any licensed vet in the UAE, with your cat or your dog. Then <a class="wl" data-page="claim">make a claim</a>.', src:['Policy wording 2026','Website › FAQ'], asked:190},
    {id:'ov2', title:'Yearly vet benefits', state:'ok', text:'Some plans include a yearly check-up and vaccinations. Your plan page shows what yours includes.', src:['Website › Plans'], asked:111}
  ]},
  {id:'pay', group:'Payments', title:'Premium and payments', sum:'How the premium is worked out and the ways to pay.', demand:356, upd:'15 Dec', links:['start'], sections:[
    {id:'oy1', title:'How the premium is worked out', state:'ok', text:'The premium depends on your pet’s age, breed and the plan you choose. Get a quote on the website in about a minute.', src:['Pricing sheet 2026','Website › Home'], asked:176},
    {id:'oy2', title:'Paying monthly', state:'ok', text:'You can pay every month or once a year, by card.', src:['Pricing sheet 2026','Agent replies, Dec'], asked:122},
    {id:'oy3', title:'Deductible and co-insurance', state:'next', text:'The deductible is the amount you pay each year before Oslo pays. Co-insurance is the share of each bill you pay after that.', src:['Policy wording 2026'], asked:97}
  ]}
];
const WK_SRC_OSLO = {
  'Policy wording 2026':{kind:'Document · PDF',when:'Uploaded 4 Nov',ex:'Accident and illness cover. Curable pre-existing conditions covered after 12 months free of treatment. Any licensed veterinarian in the UAE.'},
  'Website › Plans':{kind:'Website',when:'Crawled 20 Dec',ex:'Acupuncture & chiropractic care. Covered curable pre-existing conditions. Annual veterinary benefits.'},
  'Website › Claims':{kind:'Website',when:'Crawled 20 Dec',ex:'Send us a pic of your paid vet bill and submit it through our app.'},
  'Website › Home':{kind:'Website',when:'Crawled 20 Dec',ex:'Most claims close in 3 working days. Quick quote for your pet.'},
  'Website › FAQ':{kind:'Website',when:'Crawled 20 Dec',ex:'Can I visit any veterinarian? Can I get a sample of the insurance policy?'},
  'Claims SOP':{kind:'Notion page',when:'Synced 19 Dec',ex:'Check the paid invoice and the reason for the visit. Pay by bank transfer once approved.'},
  'Pricing sheet 2026':{kind:'Document · Sheet',when:'Uploaded 1 Dec',ex:'Premium by age band, breed group and plan. Monthly or annual payment.'},
  'Agent replies, Dec':{kind:'Chats',when:'204 agent replies',ex:'"Your policy starts the day after your first payment."'}
};
const WK_FAQ_OSLO = { op1: 'What does Oslo cover?', op2: 'Are pre-existing conditions covered?', os1: 'When does my policy start?', os2: 'Can I get a sample of the policy?',
  oc1: 'How do I make a claim?', oc2: 'How long does a claim take?', ov1: 'Can I visit any vet?', ov2: 'Are yearly check-ups included?', oy1: 'How is my premium worked out?', oy2: 'Can I pay monthly?' };
ST.wikiOslo = ST.wikiOslo || { v: 3, pages: JSON.parse(JSON.stringify(WK_OSLO)), hist: [{ v: 3, date: '20 Dec', by: 'Eric Ouisse', notes: ['Making a claim: claims close in 3 working days', 'Choosing a vet: new page'] }, { v: 2, date: '9 Dec', by: 'Eric Ouisse', notes: ['First pages: Plans and cover, When cover starts, Premium and payments'] }] };
// what customers can read: pages with at least one published section
const wkPubPages = (W) => W.pages.map(p => Object.assign({}, p, { live: p.sections.filter(x => x.state === 'ok') })).filter(p => p.live.length);
const wkFaqQ = (x) => WK_FAQ_OSLO[x.id] || (/\?$/.test(x.title) ? x.title : x.title + '?');
"""
