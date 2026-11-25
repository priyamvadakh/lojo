# Prompt for Claude Code — Drapewell Review page (full content)

Add the **Review** page for the **Drapewell** workspace to this prototype. Build it in the same structure as the Review page of the existing workspaces. Use every item listed below. Do not shorten or rewrite any text.

## 1. Before you start
- Find how workspaces and the Review page are built now (routes, components, mock data files, types).
- Copy the layout of the most complete existing Review page. Do not change shared components or other workspaces.
- Put the data below into a data file for the Drapewell workspace, for example `data/drapewell/review.ts` (or the format the prototype already uses). Parse the tables below into objects. Do not paste them into components.

## 2. Page layout
- Eyebrow: "VALIDATION". Title: "Review".
- Subtitle: "Approve, edit, or reject with a reason. A rejected draft is written again up to twice; if it's still wrong, it waits for a human answer."
- Right of header: secondary button "Tags".
- Progress line: "6 of 2205 reviewed".
- Tabs with counts: **To review 2,199** · **Approved 6** · **Human 113**.
- Tag chips (To review tab): **All 2199** · **Post-installation 326** · **Pre-installation 744** · **Pre-payment 988** · **No tag 141**. Compute all counts from the data.
- Left: list of cards. Card = question text, "N SOURCES", tag in caps (no tag → nothing). Selected card has a red outline.
- Right: detail panel for the selected card. For Approved items, label "APPROVED ANSWER", then the answer (Markdown), then numbered sources.
- For To review items there is no answer text in this prompt. Show the question, tag and sources count, and a placeholder answer: "Draft answer with N sources — waiting for review." Actions: Approve, Edit, Reject with reason.
- For Human items, show "Nothing in your documents answers this yet." and a "Write the answer" button. Show "Asked N times" when N > 1.
- Keep the selected tab and item in the URL: `?tab=approved&q=<id>`.
- The list is long: use a virtual list or paging.

## 3. Tags
| Name | Description |
|---|---|
| Post-installation | After fitting: repairs, warranty, motors and remotes not working, cleaning, complaints and refunds. |
| Pre-installation | After paying, before fitting: production, delivery dates, scheduling or moving the installation, changes to the order. |
| Pre-payment | Before the customer pays: products, fabrics, prices, quotes, offers, booking a home visit and measuring. |

## 4. Data model
```ts
type Tag = "Post-installation" | "Pre-installation" | "Pre-payment" | null; // "No tag" = null
type ReviewItem = { id: string; n: number; question: string; sources: number; tag: Tag; state: "to_review" };
type ApprovedItem = { id: string; question: string; tag: Tag; sources: Source[]; approvedAt: string; answerMd: string; state: "approved" };
type Source = { n: number; title: string; origin: "website" | "upload" | "notion"; heading?: string; quote: string };
type HumanItem = { id: string; n: number; question: string; asked: number; tag: Tag; state: "human" };
```
Make ids from the row number (`rv-1`, `ap-1`, `hu-1`).

## 5. Check
- 2,199 To review rows, 6 Approved, 113 Human.
- Tag counts in To review: Post-installation 326, Pre-installation 744, Pre-payment 988, No tag 141.
- Every Approved answer shows all its sources, and `[n]` markers match the numbered list.
- Other workspaces still work.

---

# DATA

### Tab: To review (2,199)
Format: # | Question | Sources | Tag

1 | What core principles guide Drapewell' approach to selling window treatments? | 5 | Post-installation
2 | What percentage of total building cooling costs is attributed to windows, according to energy experts cited? | 1 | Pre-payment
3 | What is the difference between thermal and standard blackout curtains regarding installation cost and performance? | 3 | Pre-payment
4 | Are there specific solutions for renters in Dubai who need window treatments without making permanent changes? | 5 | Pre-installation
5 | How much can blackout curtains reduce electricity bills in UAE homes? | 5 | Pre-payment
6 | What percentage of solar gain or heat transfer do well-fitted blackout curtains block? | 3 | Pre-payment
7 | By how many degrees can blackout curtains lower the room or nursery temperature? | 5 | Pre-payment
8 | How quickly do mid-range sets of blackout curtains pay for themselves in Dubai? | 3 | Pre-payment
9 | Do blackout curtains help reduce noise in bedrooms or apartments? | 4 | Pre-installation
10 | What is the difference between blackout curtains and room darkening curtains? | 1 | Pre-installation
11 | What safety features are essential for blackout curtains in children's rooms? | 3 | Post-installation
12 | What is the price range and payback period for ready-made versus custom blackout curtains in Dubai? | 2 | Pre-payment
13 | How do blackout curtains benefit children's sleep specifically? | 4 | Pre-installation
14 | Where can I buy child-friendly blackout curtains in Dubai? | 1 | Pre-payment
15 | Can I book a free measurement online for blackout curtains? | 5 | Pre-payment
16 | Do blackout curtains help children sleep better? | 3 | Pre-installation
17 | How many extra minutes of sleep do blackout curtains provide on average? | 2 | Pre-payment
18 | Are blackout curtains safe for kids in terms of strangulation risk? | 4 | Post-installation
19 | What specific safety features should I look for in kid-friendly curtains? | 5 | Post-installation
20 | Do blackout curtains reduce noise levels in a room? | 1 | Pre-installation
21 | How many decibels of noise reduction can felt-lined panels provide? | 3 | Pre-installation
22 | What are the quick benefits of installing blackout curtains in a kids' bedroom? | 1 | Pre-installation
23 | How much money can parents save annually on cooling by upgrading to high-GSM curtains in Dubai? | 4 | Pre-payment
24 | What percentage of monthly cooling energy is lost through bare office glass in Dubai? | 3 | Pre-payment
25 | How have searches for office curtains in Dubai increased in the past year according to Google Trends? | 1 | Pre-payment
26 | According to USGBC studies, how does daylight control affect office productivity and HVAC use? | 3 | Pre-payment
27 | What types of dense fabrics are recommended for office windows to ensure fire safety? | 2 | Pre-payment
28 | What thermal rating should an office curtain lining have to effectively block summer heat gain? | 6 | Pre-payment
29 | What is the target percentage of fabric openness for light control in office curtains? | 1 | Pre-payment
30 | Which fire certificate do building managers in Dubai typically demand before office curtain installation? | 3 | Pre-payment
31 | What heading style keeps stacks tidy and reveals more glass? | 2 | Pre-installation
32 | How much can reflective-lined office curtains cut cooling load compared to slat blinds according to DEWA audits? | 1 | Pre-payment
33 | How many working days does Drapewell.ae typically need to complete an office curtain installation after booking? | 2 | Pre-installation
34 | What fabrics are suppliers of Dubai workspace curtains recommended for professional spaces? | 3 | Pre-payment
35 | What neutral colors are best for office curtains to reduce eye fatigue? | 4 | Pre-payment
36 | Why should office curtain swatches be tested under specific lighting conditions before ordering? | 1 | Pre-payment
37 | Do blackout curtains work for offices, particularly in training rooms and boardrooms? | 2 | Pre-installation
38 | What percentage of indoor temperature can office blackout curtains lower? | 3 | Pre-installation
39 | How do ripplefold drapery and blinds compare in terms of office suitability? | 6 | Pre-payment
40 | What percentage savings can blackout curtains offer in AC costs specifically for Dubai homes during summer? | 3 | Pre-installation
41 | How much dust does a typical Dubai home gather per square metre weekly that abrades curtain fibres? | 2 | Pre-payment
42 | How much does replacing drapes for a full villa cost in Dubai compared to preventive storage costs? | 2 | Post-installation
43 | What is the recommended cleaning method for dense blackout panels before storage? | 3 | Pre-payment
44 | How can stains be pre-treated DIY style before storing curtains? | 2 | Pre-payment
45 | What is the best way to fold blackout drapes to prevent wrinkles during storage? | 2 | Pre-payment
46 | Should heavy blackout curtains be hung or folded in storage? | 2 | Pre-installation
47 | What humidity level must be kept below to prevent mould in stored curtains? | 2 | Post-installation
48 | How many silica-gel packs should be added per metre of fabric for storing blackout curtains? | 2 | Post-installation
49 | How often should curtains be aired out to keep them smelling fresh during storage? | 3 | Post-installation
50 | What is the maximum volume reduction advised when vacuum sealing curtains according to Ziploc guidelines? | 2 | Post-installation
51 | How often should vacuum-sealed curtain bins be inspected and silica packs replaced? | 3 | Post-installation
52 | How much does regular washing of curtains raise indoor PM2.5 levels over six months? | 1 | Pre-payment
53 | What percentage of solar heat gain can well-designed curtain panels block according to UAE Ministry of Energy data? | 4 | Pre-installation
54 | By what average percentage can thermal curtains trim cooling bills each year? | 2 | Pre-installation
55 | What is the minimum weight (gsm) recommended for curtains intended for extreme heat protection? | 2 | Pre-installation
56 | What UPF rating and lining material are recommended for curtains in hot climates to ensure strong protection? | 1 | Pre-payment
57 | How much can mounting curtain rods ten centimeters above the frame reduce peak indoor temperature according to Khalifa University? | 1 | Pre-payment
58 | By what percentage did a two-layer curtain system reduce compressor cycles in a Masdar Institute field study? | 1 | Pre-installation
59 | At what temperature should machine washing cycles be set for curtains to protect the fabric? | 1 | Pre-payment
60 | How long should panels soak in a tub of cold water when manually cleaning blackout curtains at home? | 1 | Pre-payment
61 | What is the specific drying method recommended for heavy fabric curtains after washing to prevent seam stretching? | 2 | Pre-payment
62 | What steam cleaning distance and speed are recommended for curtains containing liners or heavyweight drapes? | 1 | Post-installation
63 | What is the typical cost range per kilogram for professional dry cleaning of curtains in Dubai? | 3 | Pre-payment
64 | How often should washable polyester-linen blends be washed to maintain low airborne fiber counts for allergy-prone residents? | 3 | Post-installation
65 | What relative humidity level is considered ideal to deter mold growth on curtains? | 4 | Post-installation
66 | How quickly can microscopic fungi colonize curtains if they remain damp for an extended period in Dubai summers? | 3 | Post-installation
67 | What type of lining creates an air gap to reduce thermal bridging and condensation on curtains? | 3 | Post-installation
68 | How often should I clean or inspect my curtains to prevent mildew? | 4 | Post-installation
69 | What daily habits can keep curtains dry and mold-free? | 4 | Post-installation
70 | How can I stop mold from growing on curtains in the first place? | 3 | Post-installation
71 | Can you wash mold out of curtains, and what is the process? | 1 | Post-installation
72 | When should I replace mold-affected or aged curtains? | 3 | Post-installation
73 | Why do curtains wrinkle and when does this become a problem? | 4 | Post-installation
74 | What are the easiest methods to remove wrinkles from curtains without an iron? | 5 | Post-installation
75 | Can you put wrinkled curtains in the dryer to remove wrinkles? | 1 | Post-installation
76 | What steps prevent wrinkles during washing and storage? | 3 | Post-installation
77 | How often should I wash sheer curtains in Dubai's climate? | 1 | Pre-payment
78 | What is the best way to wash delicate sheer curtains by hand or machine? | 6 | Pre-payment
79 | How do I remove stains from sheer curtains without damaging the fabric? | 2 | Pre-payment
80 | Should sheer curtains be ironed or steamed? | 2 | Post-installation
81 | How should I store sheer curtains for long-term maintenance? | 3 | Post-installation
82 | Where does Drapewell offer free home visits and curtain installations? | 2 | Pre-installation
83 | Is fitting included in the price of a Drapewell order? | 3 | Pre-payment
84 | Are sheer curtains still in style for 2025? | 5 | No tag
85 | What colors are best for modern sheer curtains in 2025? | 2 | No tag
86 | What types of sheer curtains are trending now? | 5 | No tag
87 | Are there specific installation styles for minimalist or statement-making sheer curtains in 2025? | 7 | No tag
88 | Can sheer curtains be layered with other window treatments, and what are popular combinations? | 2 | No tag
89 | Where can one shop for modern sheer curtains in Dubai? | 5 | Pre-payment
90 | What are motorized blinds and how do they work? | 3 | Pre-payment
91 | Are motorized blinds the same thing as electric blinds? | 3 | Pre-payment
92 | What are the key benefits of smart window treatments like motorized blinds? | 6 | Pre-payment
93 | Are motorized blinds worth the investment for Dubai homeowners? | 5 | Pre-payment
94 | What features should one look for when buying motorized blinds? | 1 | Pre-payment
95 | Can motorized blinds be controlled by Alexa or Google Home? | 3 | Pre-payment
96 | How do motorized blinds fit into Dubai's smart-home trends and urban planning initiatives? | 5 | Pre-payment
97 | How much can one save annually by using home automation blinds in a typical Dubai penthouse? | 4 | Pre-payment
98 | What are the main differences between motorized and manual blinds? | 5 | Pre-payment
99 | Are there smart blinds that work with solar power? | 1 | Pre-payment
100 | What services does Drapewell offer for motorized blind installations in Dubai? | 3 | Pre-installation
101 | What are the specific energy and comfort benefits of automatic window treatments in open-plan villas? | 5 | Pre-payment
102 | Why are automatic blinds worth investing in? | 6 | Pre-payment
103 | What are the pros of smart curtains and blinds? | 6 | No tag
104 | What are the common drawbacks to consider before upgrading to automatic window treatments? | 1 | No tag
105 | What are the specific downsides of motorized window treatments? | 1 | No tag
106 | How long do motorized blinds typically last, and what warranties or maintenance options extend their lifespan? | 2 | Post-installation
107 | Are automatic window treatments financially worthwhile for homeowners in Dubai, and how quickly do they pay for themselves? | 4 | Pre-payment
108 | Do soundproof curtains actually block noise, and what is the typical decibel drop and Noise Reduction Coefficient (NRC) range for their multilayer options? | 4 | No tag
109 | What key features and specifications (weight, lining, installation height) make a curtain effective at reducing office noise? | 5 | No tag
110 | Which three types of builds excel at noise reduction, and what are their approximate NRC values? | 1 | No tag
111 | How do the cost, installation permanence, and NRC scores of wall panels compare to those of curtains? | 2 | No tag
112 | What are the best curtain options for open-office bays, boardrooms, and glass partitions based on NRC ratings? | 2 | No tag
113 | How can soundproof curtains be used in conjunction with other materials to achieve full-spectrum noise control? | 4 | No tag
114 | What is the estimated cost per linear metre for office soundproof curtains, and how does their ROI compare to lost productive time? | 5 | No tag
115 | How do warm versus cool tones affect energy and calm in living rooms, and how can consultants help visualize these effects? | 3 | No tag
116 | Which curtain colours work best for common spaces to balance liveliness with cosiness? | 2 | No tag
117 | How should curtain colours be matched to specific tasks or activities, such as energizing a gym or calming a study? | 2 | No tag
118 | What are five tips for aligning colour, style, and energy when selecting curtains, including advice on sample sizes and palette shifts? | 3 | Pre-payment
119 | How can curtain palettes be used as an emotional thermostat to toggle between different states like vigour and serenity? | 1 | Pre-payment
120 | What are the top seven trends for modern homes in 2025 regarding window treatments, and what market size is predicted for smart curtains? | 8 | Pre-payment
121 | What are the delivery timeframes for smart curtains versus Ikea's Fyrtur blinds? | 1 | Post-installation
122 | Do smart curtains have an energy impact compared to manual curtains? | 4 | Pre-payment
123 | How do bold curtain colors interact with warm browns or minimal rooms? | 2 | Pre-payment
124 | What percentage of Dubai residents favor sustainable interiors when cost parity exists? | 1 | Pre-payment
125 | What specific sustainability practices are leaders in 2025 curtain design? | 3 | Pre-payment
126 | How does layering an airy sheer with a motorized blackout panel function in open-concept spaces? | 7 | Pre-payment
127 | What steps should one follow to choose curtains that match minimalist interior designs? | 3 | Pre-payment
128 | What are the key characteristics of modern curtain styles for contemporary spaces? | 4 | Pre-payment
129 | What specific signs indicate it is time to replace curtains rather than clean them? | 5 | Post-installation
130 | How does fabric color choice impact heat absorption and fade rates over time? | 3 | Pre-payment
131 | What is the average cost to repair a curtain panel versus the starting cost of replacement? | 1 | No tag
132 | How do custom curtains specifically address issues like floor-to-ceiling glass or soaring arches in Dubai homes? | 4 | Pre-payment
133 | What are the specific benefits of thermal backings in bespoke curtains for west-facing rooms? | 2 | No tag
134 | What specific performance metrics do reinforced headers provide regarding curtain lifespan? | 1 | Post-installation
135 | Does ready-made curtain stock include fire-resistant linings by default? | 2 | Pre-payment
136 | What specific questions should be asked before ordering custom curtains to protect the budget? | 6 | Pre-payment
137 | Do Drapewell' curtain headings accept retrofit motors for later motorisation? | 1 | Post-installation
138 | Does Drapewell have physical showroom locations open to the public? | 3 | Pre-payment
139 | What motorization options does Drapewell provide for smart home integration? | 2 | Post-installation
140 | What is the warranty period for manufacturing defects on fabrics and rails? | 2 | Post-installation
141 | Is there a specific warranty for motorized curtain systems? | 3 | Post-installation
142 | Can customers pay their order using Tabby or Tamara? | 5 | Pre-payment
143 | How much of the total cost must be paid upfront to confirm an order? | 3 | Pre-payment
144 | What is the timeframe for cancelling or modifying an order after payment? | 4 | Pre-payment
145 | Are refunds available after the cancellation window has passed? | 1 | Post-installation
146 | What forms of payment does Drapewell accept for orders? | 2 | Pre-payment
147 | Is it possible to get an estimate online before booking a visit? | 3 | Pre-payment
148 | How quickly is a custom quote provided after the measurement visit? | 2 | Pre-payment
149 | What preparations are required by a customer before an installation day? | 4 | Pre-installation
150 | Does Drapewell offer removal services for old curtains? | 2 | Pre-payment
151 | Is the visit required for estimation free of charge? | 2 | Pre-payment
152 | How does Drapewell handle payment plans versus upfront payments? | 6 | Pre-payment
153 | Does the 50% advance payment option require the balance to be paid immediately? | 2 | Pre-installation
154 | How does the company determine which curtains suit a specific space? | 2 | Pre-payment
155 | How do motorized shades enhance design flexibility? | 2 | No tag
156 | Can existing curtains be upgraded to motorized versions? | 3 | Post-installation
157 | What areas of Dubai and Abu Dhabi does the support team cover? | 3 | Pre-installation
158 | What are the specific benefits of aluminium blinds in Dubai homes? | 6 | No tag
159 | When should faux wood blinds be used instead of real wood in the UAE? | 1 | No tag
160 | Who are the specific professional groups that Drapewell builds its services for? | 5 | Pre-payment
161 | What is the recommended minimum GSM for child-safe curtain fabric? | 3 | Post-installation
162 | What is the cost range per metre for standard dim-out office curtains starting in Dubai? | 1 | Pre-payment
163 | What specific maintenance step is required before washing blackout curtains to prevent damaging the coating? | 2 | Pre-payment
164 | Do sheer curtains shrink when washed, and how can I prevent it? | 4 | Pre-payment
165 | How have motorized blinds evolved compared to voice-controlled bulbs in Dubai's smart-home scene? | 4 | Pre-payment
166 | What is the average lifespan range for curtains in Dubai if maintenance is neglected versus maintained? | 2 | Post-installation
167 | What is the fastest process to get custom curtains made in Dubai according to the text? | 3 | Pre-payment
168 | What are the upfront costs per meter for manual blackout curtains, manual roller blinds, motorised curtain tracks, and motorised roller blinds in Dubai? | 4 | Pre-payment
169 | By what percentage do automatic window treatments reduce annual energy usage, and can you provide a specific example of savings on AED costs? | 3 | Pre-payment
170 | What specific energy savings and cost figures can be calculated for a west-facing 10 m run of motorised blinds in Dubai? | 4 | Pre-payment
171 | How much heavier are acoustic drapes compared to regular décor curtains, and what NRC values do standard décor curtains typically have? | 1 | No tag
172 | What are the three biggest categories of errors homeowners make when choosing curtains in Dubai, and how can they be avoided? | 4 | Pre-payment
173 | How do different colours influence mood, heart rate, and focus, and which specific colours are considered most calming for bedrooms? | 5 | No tag
174 | How do cultural nuances in the UAE affect colour choices for specific settings like majlises or multicultural projects? | 2 | Pre-payment
175 | What is the triple filter method for picking a curtain color that aligns culture, room purpose, and personal preference? | 2 | Pre-payment
176 | What materials are recommended for sheer curtains to ensure strength and eco-friendliness? | 5 | Pre-payment
177 | How does a gap-free fit from tailored fabrics impact cooling loads compared to store-bought panels? | 4 | Pre-payment
178 | What is the annual cooling cost for a typical three-bedroom villa and how much can tight-fitting curtains save? | 2 | Pre-payment
179 | What happens if a customer fails to verify their booking via OTP or WhatsApp? | 2 | Pre-payment
180 | What full details must I provide if I want to book a visit via an AI agent? | 2 | Pre-installation
181 | How do I respond if a specific booking slot is not available for my desired date and time? | 9 | Pre-installation
182 | What should I tell the support team if an OTP code does not arrive after requesting it for a visit booking? | 1 | Pre-installation
183 | Is my free home visit confirmation message sent automatically by the system after booking? | 3 | Pre-installation
184 | What specific fields must be updated in Respond.io once a visit is booked to prevent unwanted lead reminders? | 2 | Pre-installation
185 | When will my consultant call me or message me before they arrive for a confirmed visit? | 4 | Post-installation
186 | What information should I expect to receive if my consultant is running late for an appointment? | 3 | Post-installation
187 | What steps will be taken immediately if a technician no-shows or fails to arrive as promised? | 5 | Post-installation
188 | Who is responsible for checking and correcting the assignment of same-day visit tasks in Tookan before 8:00 am? | 4 | Post-installation
189 | What is the standard warranty duration for manual curtains and blinds, and how long does it last for motors? | 2 | Post-installation
190 | Does leaving a Google review after installation extend the warranty on manual products? | 3 | Post-installation
191 | What tag must be applied in Respond.io and what is the expected turnaround time for an urgent quotation change request? | 2 | Pre-payment
192 | What are the steps to check an agent's availability on the Drapewell platform? | 5 | No tag
193 | What is the procedure to book a visit specifically for a technical team or shadowing visit, including how to handle Tookan dispatching and trainee notes? | 3 | No tag
194 | What specific information must be collected before booking a visit requested via WhatsApp? | 2 | Pre-payment
195 | How do I identify and qualify B2B leads found on bookings where 'Professional' is checked versus manual inbound leads? | 5 | Pre-payment
196 | What criteria determine if a lead in the B2C flow should be assigned to the B2B team (Fuvez)? | 2 | Pre-payment
197 | What specific template content is recommended for the first outreach in a B2B reactivation campaign? | 5 | Pre-payment
198 | How do I report daily metrics regarding B2B lead qualification and conversion in Slack? | 3 | Pre-payment
199 | How long does a home visit for a quote take? | 3 | Pre-installation
200 | What happens to the chat follow-up if the client goes quiet after an estimate? | 2 | Pre-payment
201 | Can an AI agent state a discount or final price directly in the chat? | 6 | Pre-payment
202 | In which stage of the process does the client's patience run shortest, and what are their typical states at this point? | 3 | Pre-installation
203 | Who owns post-installation conversations versus who handles defects and payments in the company structure? | 4 | Post-installation
204 | Who decides on discounts, refunds, or free fixes that are promised in the customer service conversation? | 5 | Post-installation
205 | What is the deadline for replying to negative reviews versus 5-star reviews, and who owns these replies? | 3 | Post-installation
206 | What specific information must be included in a formal legal email sent for failed payments on Days 5-6? | 2 | Post-installation
207 | When does the company involve the legal team for failed payments? | 2 | Pre-installation
208 | How long does it take to complete the collection, alteration, and reinstallation of curtains for a client request? | 3 | Post-installation
209 | What are the exact steps to close an issue with an unresponsive client in the system? | 3 | Post-installation
210 | Who is informed when an issue is closed due to client unresponsiveness, and why? | 1 | Post-installation
211 | What payment methods can I use for my order? | 4 | Pre-payment
212 | If I pay 50% upfront, when is the remaining balance charged? | 3 | Pre-installation
213 | Is there a fee for paying with instalments or Tamara? | 4 | Pre-payment
214 | What is the full bank transfer information including IBAN and BIC? | 3 | Pre-payment
215 | Can I use my existing curtains from another brand for installation, or do you only install your own? | 3 | Post-installation
216 | How much notice must I give to reschedule my free visit appointment? | 3 | Pre-installation
217 | How soon after cancellation of an order will I receive my refund? | 3 | Post-installation
218 | If I cancel my order after the first 24 hours, is there a fee or does the fabric cost count? | 3 | Pre-installation
219 | What tags should I use in Respond.io if a client has not replied after two follow-ups? | 7 | No tag
220 | If the AI agent answered my question, what tag indicates no human has intervened yet? | 2 | No tag
221 | What happens if the automatic charge for a 50% deposit balance fails after delivery? | 1 | Post-installation
222 | What are the standard lead times for window installation? | 4 | Post-installation
223 | Is there an express option available if I need windows installed sooner than the standard time? | 5 | Post-installation
224 | If I want to delay installation but keep my fabrics reserved, when will production start? | 2 | Pre-payment
225 | How often will you re-contact me if my order is on hold without a confirmed resumption date? | 3 | Pre-payment
226 | When do I receive automated confirmation and installation reminders for my appointment? | 3 | Post-installation
227 | What happens if I confirm my installation date verbally but never click the confirmation link? | 2 | Post-installation
228 | Do you offer tie-backs free of charge if added to my curtain order? | 1 | Pre-payment
229 | Is there a fee if I add tie-backs after installation instead of at the time of order? | 1 | Pre-payment
230 | Is there a minimum order value to accept cash payments on site? | 2 | Pre-payment
231 | What should I do if my sales agent does not have change for a large cash payment on site? | 5 | Pre-payment
232 | How frequently must sales staff confirm they carry the required fabric catalogues? | 1 | Pre-payment
233 | When does the installation confirmation call or WhatsApp template for a paid order need to be sent? | 6 | Post-installation
234 | If I ask to see my order summary before production, what link do you use to show me the current details? | 5 | Pre-installation
235 | How many days after payment should the confirmation call be attempted at the latest? | 2 | Post-installation
236 | What is the time limit for a client to confirm or request changes to their order before it proceeds as listed? | 2 | Pre-installation
237 | What do I tell a client if their fabric is unavailable at the time of confirmation? | 6 | Pre-payment
238 | What information must a client provide on WhatsApp if they do not know if a building permit is required for drilling? | 4 | Pre-installation
239 | How do I identify an order in Respond.io that is scheduled for installation today? | 1 | Pre-installation
240 | If I ask when the installation team will arrive today, what should you tell me if they are running on schedule? | 3 | Pre-installation
241 | At what point in time should an 'installer no-show or late' ticket be raised if a supplier updates Tookan poorly? | 3 | Post-installation
242 | If the team is unreachable during installation day, who do I escalate the issue to after 30 minutes and after an hour respectively? | 4 | Post-installation
243 | If I request express installation but no slot is available within that window, how is the express fee handled? | 2 | Pre-installation
244 | What are the conditions under which an express installation option is offered to clients who need it sooner than the standard time? | 3 | Pre-installation
245 | What is the process and payment requirement if a client agrees to add the express installation option to their order? | 2 | Pre-installation
246 | How should staff respond to clients asking if an express installation is possible for specific orders involving motorized units, out-of-stock fabric, or large orders? | 5 | Pre-installation
247 | How can staff verify if a client has already paid for an express delivery option on their order? | 2 | Pre-installation
248 | What are the steps for adding an express option line item and sending a payment link in the WooCommerce system? | 3 | Pre-installation
249 | What is the rule regarding promising specific installation dates before Installation coordination has assigned the supplier? | 4 | Pre-installation
250 | How should I handle an order where the client requests installation in less than 4 business days without paying extra? | 5 | Pre-installation
251 | What do different curtain colours (red, yellow, green, blue, purple) symbolize culturally and emotionally? | 2 | No tag
252 | Is vacuum sealing a viable option for storing curtains effectively in Dubai? | 1 | Pre-payment
253 | How do acoustic curtains compare to dedicated soundproofing materials like floor baffles in rooms with high noise levels (above 70 dB)? | 2 | No tag
254 | What safety features are included for kids and pets in curtain systems? | 5 | No tag
255 | Which team should I contact if I am having an issue that requires a goodwill exception to the standard warranty terms? | 6 | Post-installation
256 | What is the maximum allowable time frame for scheduling a revisit before the client needs to wait longer than acceptable? | 4 | Pre-installation
257 | How do I handle outbound reactivation of stale B2B leads, including the number of touches and wait times between contacts? | 1 | Pre-payment
258 | What is the specific procedure to change a payment schedule if an installation has been delayed due to an issue or reschedule? | 4 | Post-installation
259 | How long does it take for a bank transfer to be confirmed after I send it? | 1 | Pre-installation
260 | What is the minimum notice required to reschedule a paid installation appointment? | 2 | Pre-installation
261 | Who should I talk to regarding holds and re-endorsement of an installation order? | 5 | Post-installation
262 | If I cannot be home when the team arrives, what is the standard waiting procedure? | 1 | Post-installation
263 | What happens to my remaining balance payment if items were missing or the site was not ready on installation day? | 2 | Post-installation
264 | What specific details must be checked regarding motorised orders before confirming installation? | 5 | Pre-installation
265 | Where should staff look to find the current price list for calculating express installation fees based on the number of windows? | 2 | Pre-payment
266 | Which internal Slack procedure and team members should be contacted when a client refuses to pay but insists on early installation? | 2 | Pre-installation
267 | Are your fabrics OEKO-TEX certified? | 1 | Pre-payment
268 | Do you install blinds on balcony doors or very wide openings? | 6 | Pre-installation
269 | Can I get an express installation option if I am in a hurry? | 2 | Pre-installation
270 | Who decides on discounts, refunds, or free upgrades? | 7 | Pre-installation
271 | What are your office hours for WhatsApp support? | 1 | No tag
272 | What is the process for requesting an exception (e.g., express install) if the standard time isn't enough? | 4 | Pre-payment
273 | Do you cover specific areas like Abu Dhabi or remote locations? | 4 | Pre-installation
274 | What happens if I pay but don't receive my installation date confirmation within 24 hours? | 3 | Pre-installation
275 | Can I opt out of receiving automated reminders from your team? | 2 | Pre-installation
276 | What is the procedure and deadline for escalating a case to the legal team for failed payments? | 4 | Pre-payment
277 | How much does a curtain alteration (ALT-1) cost per curtain, and what are the prices for pickup and drop-off (ALT-2)? | 1 | Post-installation
278 | What is the maximum time allowed to reinstall altered curtains after they have been collected? | 3 | Post-installation
279 | Under what specific conditions will a payment balance be moved to the legal track instead of being chased internally? | 5 | Pre-payment
280 | How should an existing subscription in Stripe be managed if a client has an open issue or delayed installation? | 4 | No tag
281 | Who decides on refund amounts, discount corrections, and goodwill gestures now that Account Managers are out of the loop? | 4 | Pre-installation
282 | How can I change my installation date if the current slot does not work for me? | 2 | Pre-installation
283 | What specific information is included in the document pack sent to me for the installation team's trade licence and permits? | 6 | Pre-installation
284 | When must I provide an approved permit to avoid having my installation slot cancelled or rescheduled? | 3 | Pre-installation
285 | What happens if the building refuses the installation team listed in the document pack? | 3 | Pre-installation
286 | If I need to delay my installation due to ongoing renovations, should you reserve my fabrics or hold my order completely before production? | 3 | Pre-installation
287 | What is the maximum time an order can remain on hold (#HOLD) before checking fabric availability again? | 3 | No tag
288 | If you cannot come at the requested morning time slot, will you try to arrive later on the same day (e.g., 4 pm)? | 2 | Pre-installation
289 | Do I need to provide my own home-automation provider if I have a motorised order? | 4 | Pre-payment
290 | If your technician reports that my home-automation provider is unreachable within 30 minutes, how do you proceed with the installation? | 4 | Pre-installation
291 | What specific preparations does the client need to make before the installation team arrives? | 2 | Pre-installation
292 | Will the installation process create dust or require drilling, and should I cover my furniture? | 3 | Pre-installation
293 | Is it okay if my walls are not painted yet or if renovation is ongoing when the team comes? | 1 | Pre-installation
294 | When do I need to be home for installation if I cannot attend in person? | 2 | Pre-installation
295 | What happens if the site is not ready by my scheduled installation date? | 3 | Pre-installation
296 | Who can sign off on the installation for me if I am not home? | 3 | Pre-installation
297 | Is there an additional fee for express installation, and how is it calculated? | 4 | Pre-payment
298 | How can I pay the extra fee to add the express option to my order? | 3 | Pre-payment
299 | How long is the window during which I can change my order details for free? | 3 | Pre-payment
300 | What happens if I try to change my order after the 24-hour window has passed? | 3 | Pre-payment
301 | What should I prepare to make sure the consultant can access my windows easily? | 2 | Pre-payment
302 | What happens if a required permit to drill is missing? | 7 | Pre-installation
303 | How do I get an exact price for curtains and blinds? | 2 | Pre-payment
304 | What specific questions must be asked and confirmed with the client regarding window opening and motorised orders before scheduling installation? | 3 | Pre-installation
305 | If I want to pause an order before production starts, how long can I hold it? | 3 | Pre-payment
306 | How much does re-stitching or basic repair services cost in Al Quoz workshops? | 3 | Post-installation
307 | What do you do if the installer slot has passed and the team is still late with no update for more than an hour? | 4 | Post-installation
308 | If I need a revisit for fabric selection or re-measurement, how should the appointment comment be formatted in the Drapewell App? | 3 | Pre-payment
309 | What happens if my sales consultant reports that a technical assessment is needed during the visit? | 3 | Pre-installation
310 | Can I pay 50% cash as a deposit and the remaining 50% in cash after installation? | 1 | Pre-payment
311 | What is the difference between a fabric reservation (#RESERVE) and an order hold (#HOLD)? | 2 | Pre-payment
312 | Can an agent offer a same-day visit if my booking page does not list one? | 3 | Pre-installation
313 | Who owns a conversation with an open issue-log entry regarding installation issues? | 2 | Post-installation
314 | Can I pay by cash, and are there any conditions? | 4 | Pre-payment
315 | Who is responsible for deleting and recreating Stripe subscriptions when issues arise after installation? | 4 | Post-installation
316 | How can a Google review extend the product warranty duration? | 2 | Post-installation
317 | Why is a final price not given directly by the chat agent, and when is it confirmed? | 3 | Pre-payment
318 | How does the company estimate prices via chat for a single window using the website? | 4 | Pre-payment
319 | If the client asks for a revisit with the original sales agent who is unavailable, how do I proceed and what note should I add? | 4 | Pre-installation
320 | What are the SLAs for checking 'Not finalized' bookings and contacting clients via call or WhatsApp? | 3 | Pre-payment
321 | If a client needs a revisit before payment, how do I reschedule it without creating a new booking? | 4 | Pre-installation
322 | Where can I find photos of specific fabrics or styles before booking a visit? | 2 | Pre-payment
323 | How long should I wait for a quotation after a home visit, and when can installation be scheduled? | 4 | Pre-installation
324 | How do ultra-light poly-linen blends affect solar gain and AC loads in south-facing rooms? | 2 | Pre-payment
325 | How do zebra blinds handle light and privacy simultaneously? | 2 | No tag
326 | How do wooden blinds provide heat protection compared to fabric options? | 2 | No tag
327 | Are blackout curtains recommended for Dubai's climate, and why? | 4 | No tag
328 | How does the process for booking, visiting, and choosing curtains work? | 5 | Pre-payment
329 | What types of blinds are available from Drapewell? | 3 | Pre-payment
330 | Is Drapewell a trusted choice for bespoke curtains in Dubai? | 4 | Pre-installation
331 | What specific curtain fold styles are popular in modern homes and how do they affect ceiling perception? | 2 | Pre-payment
332 | Do smart curtain tracks require a DIY fitting process? | 3 | Pre-installation
333 | How can using light, cool shades make a room appear bigger, and what installation technique enhances this effect? | 1 | No tag
334 | What is the primary advantage and limitation of using curtains compared to solid walls or dedicated acoustic traps for sound control? | 2 | No tag
335 | How much productivity is lost in loud office environments, and why are soundproof curtains preferred over drywall partitions for offices in Dubai? | 3 | No tag
336 | Who are the ideal candidates for investing in smart window systems versus those who should stick with manual rods? | 4 | Pre-payment
337 | What fabric and finish considerations are needed for smart curtain solutions in Dubai's coastal climate? | 9 | Pre-payment
338 | Are sheer curtains good for privacy? | 4 | No tag
339 | How do I de-wrinkle hanging curtains using steam or shower techniques? | 3 | Post-installation
340 | What cleaning techniques protect against mold and mildew recurrence? | 3 | Post-installation
341 | What specific treatments or linings help prevent mold on curtains? | 5 | Post-installation
342 | Which curtain fabrics are more resistant to mold and mildew? | 4 | Post-installation
343 | Can blackout curtains be used effectively in living rooms? | 4 | Pre-installation
344 | Are there specific installation tips to maximize the energy efficiency of blackout curtains? | 1 | Pre-installation
345 | Is the free home visit required to get a quotation? | 1 | Pre-payment
346 | How can customers in Dubai and Abu Dhabi reach the Drapewell team for quick support? | 3 | Pre-installation
347 | Who will be visiting my home for the initial measurements? | 2 | Pre-payment
348 | Why does Drapewell refuse requests to alter existing curtains or remove/replace layers after installation? | 3 | Post-installation
349 | If I request a new installation time that is already fully booked, what options are available to me? | 2 | Pre-installation
350 | What bold patterns and colors are trending for curtain designs in Dubai showrooms? | 4 | Pre-payment
351 | What specific compatibility checks (motors/protocols) are performed before the installation of a motorised curtain? | 2 | Pre-installation
352 | Who is responsible for obtaining a permit if the client says they need it but no documents were previously sent? | 3 | Pre-installation
353 | How should I enter the last name for a new booking made by an internal team, and what is the secret OTP code? | 2 | Pre-installation
354 | What are the visit codes used in the comment field to differentiate between new visits, revisits before payment, and revisits after payment? | 3 | No tag
355 | When should I use the OTP clean-up procedure instead of calling the client directly? | 3 | Pre-payment
356 | How do I handle a client who claims they never tried to book but has a row in the clean-up sheet? | 5 | Post-installation
357 | How is the comment format structured for a post-payment revisit involving a technical issue? | 3 | Post-installation
358 | Which emirates or areas are covered for installations, and is there a surcharge for distant locations? | 4 | Pre-payment
359 | Do you offer a showroom or a sample-pickup point if I cannot have a home visit? | 6 | Pre-payment
360 | What are the possible lead times and associated fees for an express installation option? | 2 | Pre-installation
361 | Do you offer a discount for this week? | 4 | Pre-payment
362 | How long does it take to complete the work/production? | 6 | Pre-installation
363 | Can I open a work order without insurance? | 3 | Pre-payment
364 | What are your timings for the home visit? | 5 | Pre-payment
365 | Are these items different? Do they look the same? | 1 | Pre-payment
366 | Do you have an example of previous UGC content (sofa/home interior)? | 2 | Pre-payment
367 | Can you confirm the installation time? | 3 | Pre-installation
368 | Do you have motorized options only? Can you make manual ones? | 3 | Pre-payment
369 | Do you need access to the property? | 2 | Pre-installation
370 | Can you come between 2-5pm at Plaza Boulevard building 2? | 1 | Pre-installation
371 | How can I provide authorization/contact for forms? | 5 | Pre-installation
372 | Can you resend the Google Form link? | 3 | Pre-payment
373 | Is my welcome code added when I booked? | 2 | Pre-payment
374 | Can you come at 4pm tomorrow? | 3 | Pre-installation
375 | Are these items available? | 4 | Pre-payment
376 | Can they come earlier than the scheduled time? | 4 | Pre-installation
377 | Did someone from your team come to my home and let me select fabric? Please follow up. | 3 | Pre-payment
378 | Do you install curtains that have come off the track? | 2 | Post-installation
379 | Have you already selected the fabric I want? | 3 | Pre-payment
380 | Is there any update on my curtains? | 2 | Pre-installation
381 | What is this? You are sending an old and used curtain rod. | 4 | Pre-payment
382 | I paid on Saturday, please confirm. | 2 | Pre-payment
383 | Is this style available? I saw a picture like this on your website. | 8 | Pre-payment
384 | I have an issue with the motor; it's not closing fully. | 1 | Post-installation
385 | Team informed us that another team will come. Is this correct? | 2 | Pre-installation
386 | Can I get an update please? | 6 | Post-installation
387 | Is there an opportunity to have a 19:30 slot? Otherwise I will need to schedule it another day. | 6 | Pre-installation
388 | Is there no slot available before Saturday other than Thursday at 2? | 2 | Pre-installation
389 | Please send me the link for payment. | 5 | Pre-payment
390 | Is your team coming today/tomorrow? | 6 | Pre-installation
391 | Hi, can I book a viewing to measure my space? | 2 | Pre-payment
392 | Then when will you install? | 4 | Pre-installation
393 | I want to change the size and curtain rod before placing my order. | 2 | Pre-payment
394 | Hello! At what time tomorrow? | 3 | Pre-installation
395 | Can I speak to a manager please? | 2 | No tag
396 | Can you let me know (status of work/quote)? | 2 | Pre-payment
397 | Can you ask the manager I spoke to earlier to call me back? I have a point to discuss. | 5 | No tag
398 | You don't have it on record? | 3 | Pre-installation
399 | The price is still too high. Will you lower it? | 4 | Pre-payment
400 | From your side, you have to apply to Emaar for a day pass. Can you let me know if there is approval from my side. | 2 | No tag
401 | Can you come to take measurements but I would also like to see the available curtains designs, fabric, tulle and options before making a decision. | 6 | Pre-payment
402 | Which place have they gone? When will they return? | 3 | Post-installation
403 | Can I get an approximate time for installation/arrival? | 3 | Pre-installation
404 | Part payment now and again remaining payment on 27-Nov. Is this possible? | 4 | Pre-installation
405 | Please confirm what time you come, today or tomorrow to install? | 2 | Post-installation
406 | How can I make a payment? | 5 | Pre-payment
407 | What are the prices for different fabric or blind options? | 3 | Pre-payment
408 | When is it possible to have blinds or curtains installed? | 3 | Pre-installation
409 | Can I book the service for a specific date and time? | 2 | Pre-installation
410 | Are there any special offers or discounts available? | 3 | Pre-installation
411 | Why do I need a verification code? | 7 | No tag
412 | Do you have specific fabrics or styles in stock (e.g., linen, sheer, blackout)? | 3 | Pre-payment
413 | Does your team handle the electrical connection and building approval? | 4 | Pre-installation
414 | Do you have a showroom? | 2 | Pre-payment
415 | Do you do blinds? | 3 | Pre-payment
416 | Can I get a quote for the curtains? / What is the price/price for X type of curtain? | 3 | Pre-payment
417 | Can I book a home visit/measuring appointment? / Is there an earlier slot? / Can you come today/at this time? | 2 | Pre-installation
418 | Do you offer installation services? / Is the home visit free? | 3 | Pre-installation
419 | Do you offer discounts? / Do you have a promotion right now? | 5 | Pre-payment
420 | Will there be noise during installation? | 2 | Pre-installation
421 | What is the price/quote/cost for curtains/blinds/installation? | 3 | Pre-payment
422 | Is payment by cash accepted? | 5 | Pre-payment
423 | Can I get an invoice to pay immediately? | 4 | Pre-installation
424 | Is a representative coming today? | 4 | Pre-installation
425 | How many hours will installation take? | 3 | Pre-installation
426 | Can they do it by 12 (noon)? | 2 | Pre-installation
427 | If items are in stock, can you fix it before the scheduled time? | 3 | Pre-installation
428 | When is the soonest visit you can book? | 4 | Pre-installation
429 | Can we book a visit for Friday afternoon? | 1 | Pre-installation
430 | How long will the quote take to finalize? | 4 | Pre-payment
431 | Can you calculate an estimate cost before the visit? | 3 | Pre-payment
432 | If installation cannot happen as expected (tomorrow/days), will you cancel and refund? | 2 | Pre-installation
433 | Can someone come on Friday with samples and to measure? | 4 | Pre-payment
434 | Can you combine remote system and smart home integration? | 2 | Post-installation
435 | Can you send someone to replace the pull cord track on Monday? | 3 | Pre-installation
436 | Can you send a video or pictures to help me choose a style? | 2 | Pre-payment
437 | There are faults in production; can you send someone for inspection/repair? | 3 | Post-installation
438 | Can we schedule the visit for 5 PM? | 4 | Pre-installation
439 | Once I review the options, can I finalize and pay then? | 3 | Pre-installation
440 | Is your price too high? Is there a cheaper option? | 7 | Pre-payment
441 | Is installation possible tomorrow or later in the week (Thursday/Friday)? | 3 | Pre-installation
442 | Do I need an ID/permit for someone to access my apartment? | 2 | Pre-installation
443 | Why have a team shown up now instead of as scheduled? | 2 | Post-installation
444 | Can you give the price for both styles/options? | 2 | Pre-payment
445 | How much does it cost to fix that issue? | 4 | Post-installation
446 | I will need a rough price for curtains. | 3 | Pre-payment
447 | When are you available for installation/home consultation? | 3 | Pre-payment
448 | Is installation free? | 3 | Pre-installation
449 | Do you offer service in Abu Dhabi? | 3 | Pre-payment
450 | Do you install existing curtains or only new ones? | 3 | Post-installation
451 | Can we cancel the booking for tomorrow? | 4 | Pre-installation
452 | Can I book a visit for measurements after handing over the apartment? | 3 | Pre-installation
453 | Do you offer curtain cleaning services where you remove, wash, and rehang them? | 1 | Post-installation
454 | Do you install blinds as well as curtains? | 3 | Pre-payment
455 | Do you offer blackout curtains/sheer curtains? | 3 | Pre-payment
456 | Can I install a double-track system for future use of blackout curtains? | 2 | Pre-payment
457 | Can you send a quotation link? | 3 | Pre-payment
458 | Can you confirm if specific fabric references are available? | 3 | Pre-payment
459 | How can I make the quote cheaper? | 6 | Pre-payment
460 | Are you available on weekends or evenings? | 2 | Pre-payment
461 | Is someone coming later for measurements? | 5 | Pre-payment
462 | Would it be possible to arrange a visit to view samples and catalogues? | 1 | Pre-payment
463 | Can you confirm the time of the visit? | 3 | Pre-installation
464 | When can we get installation? | 5 | Pre-installation
465 | Is it possible to book an appointment for today? | 2 | Pre-payment
466 | Can you give me a further discount? | 5 | Pre-payment
467 | Can anyone come today to give a quote? | 3 | Pre-payment
468 | How much are the prices? | 3 | Pre-payment
469 | Can you confirm that the meeting time can change? | 2 | Pre-installation
470 | Can I book an appointment for a free measurement visit? | 3 | Pre-payment
471 | Can you visit on Saturday? | 1 | Pre-installation
472 | Can I send you the driver details? | 4 | Pre-installation
473 | Are you free this morning for a measurement visit? | 5 | Pre-payment
474 | Can I reschedule for 3pm? | 2 | Pre-installation
475 | Is it possible to get it done earlier? | 3 | Pre-installation
476 | Can you share the previous invoice? | 3 | Pre-installation
477 | Is this being installed tomorrow? | 4 | Pre-installation
478 | Can we pay the rest in cash? | 5 | Pre-payment
479 | Would you be able to give me a call? | 3 | Pre-installation
480 | What about American pleats? How much would that cost? | 1 | Pre-payment
481 | How much for curtains and installing? | 3 | Pre-payment
482 | Is this for today? | 4 | Pre-installation
483 | Can you share the photo or explain the difference? | 2 | Pre-payment
484 | Do we need one motor or two? | 3 | Pre-payment
485 | Can I use the curtains with my mobile app to close or open them? | 3 | Pre-payment
486 | Can I get it done any earlier? | 3 | Pre-installation
487 | Do you have a double-layer setup with sheer and blackout curtains? | 4 | Pre-payment
488 | Can we book that in? | 4 | Pre-payment
489 | I would like to finalize my curtains with above fabric. | 3 | Pre-payment
490 | Is it possible to cancel the order? | 3 | Post-installation
491 | Can I pay 50% now? | 3 | Pre-payment
492 | Are there available fitting slots? | 5 | Pre-installation
493 | Can I reschedule my appointment? | 3 | Pre-installation
494 | Will my team/technician be here today? | 6 | Pre-installation
495 | How much warranty do you provide? | 3 | Post-installation
496 | Do you make custom-made/curtain repairs? | 4 | Post-installation
497 | Can you confirm receipt of payment? | 4 | Pre-payment
498 | Will I need to pay extra for changes/modifications? | 3 | Pre-installation
499 | Can you come to take measurements? | 3 | Pre-payment
500 | How much do the curtains cost? / Can you calculate the approximate cost? | 2 | Pre-payment
501 | What is the timeline for production and installation? | 7 | Pre-installation
502 | Can we arrange a home visit? | 4 | Pre-payment
503 | Do you offer upholstery services? | 2 | No tag
504 | Can I pay by card (credit/debit)? | 3 | Pre-installation
505 | What personal information (Full Address, Name, Email) is required from a customer to proceed with booking or support? | 4 | Pre-payment
506 | Does the company offer installation services in Ras Al Khaimah (RAK)? | 3 | Pre-installation
507 | What is the standard discount percentage for orders, and are there exceptions for first-time customers? | 1 | Pre-payment
508 | Does a booking confirmation include a warranty on products and installation? | 2 | Post-installation
509 | Is there a discount active on orders this week? | 3 | Pre-payment
510 | Can you install without the customer being present? | 2 | Pre-installation
511 | How much is a home visit/quote? | 2 | Pre-payment
512 | Can you activate a discount offer or quote I already received? | 5 | Pre-payment
513 | Will the curtains be ready for installation on Saturday? | 2 | Pre-installation
514 | Can you share your trade license number? | 2 | Pre-installation
515 | Can you send please (the estimate/quotation)? | 2 | Pre-payment
516 | Would it be possible to share estimates for both (options)? | 2 | Pre-installation
517 | What is the best price you can give? | 3 | Pre-payment
518 | What time are you coming to install/make a visit? | 3 | Post-installation
519 | Why isn't it done/Is there a delay? | 6 | Post-installation
520 | How much does X cost? / Can you tell me the price for X? | 3 | Pre-payment
521 | Can you write to me / contact me? | 4 | Pre-installation
522 | Are you coming today and if so, what time? | 3 | Post-installation
523 | Can we plan it for next week/the Xth? | 2 | Pre-installation
524 | Do you have fabric similar to the photo? | 3 | Pre-payment
525 | Can I arrange a home visit for measurements? | 5 | Pre-payment
526 | When will someone come to measure my windows? | 3 | Pre-payment
527 | What time are you available for a visit? | 2 | Pre-installation
528 | Can you come at a specific time (e.g., afternoon, 4pm)? | 5 | Pre-installation
529 | How long does it take to make the curtains after measurements? | 1 | Pre-installation
530 | What is the cost for curtains/blinds in my apartment/room? | 4 | Pre-payment
531 | Do you have this specific fabric/color available? | 4 | Pre-payment
532 | Do you offer motorized blinds and how are they controlled (app/group)? | 2 | Post-installation
533 | Can I see fabric samples? | 2 | Pre-payment
534 | Is there a rush or express service option for installation? | 5 | Pre-installation
535 | Will the team come to fix an installation issue? | 3 | Post-installation
536 | Can someone collect old curtains and bring new ones? | 2 | Pre-installation
537 | Is this quote free? | 3 | Pre-payment
538 | Do you have pink curtains? | 1 | Pre-payment
539 | Can we prioritize installation for only a few rooms? | 4 | Pre-installation
540 | What permit do I need for you to visit? | 4 | Pre-installation
541 | Can I save my measurements and selections for later? | 5 | Pre-payment
542 | Can you come to Sharjah? | 3 | Pre-payment
543 | Can you come to Al Ain? | 3 | Pre-payment
544 | Can you help with installing existing curtains today? | 3 | Pre-payment
545 | Do you offer samples of motors and railings for this requirement? | 2 | Post-installation
546 | Will come back to you | 4 | Pre-payment
547 | Is there a catalog available? | 1 | Pre-payment
548 | Are permits required? | 2 | Pre-installation
549 | Can I get the blinds made after 1 pm? | 5 | Pre-payment
550 | When do you have availability? | 5 | Pre-installation
551 | What is the refund policy if issues arise? | 5 | Post-installation
552 | When will they arrive to fix the issue? | 7 | Post-installation
553 | Hello, could you confirm the visit time for tomorrow? | 1 | Pre-payment
554 | Who is coming for the visit? | 4 | Pre-payment
555 | Do you work in Abu Dhabi or only Dubai? | 3 | Pre-payment
556 | Have you finished the requested task? | 5 | Pre-installation
557 | Can I get the details over here? | 1 | Pre-installation
558 | Does your team install custom fabric curtains that differentiate you from other shops? | 2 | Post-installation
559 | Do you offer curtain repairs? | 3 | Post-installation
560 | Is the discount applicable to my current order? | 5 | Pre-payment
561 | Can I see the image of the bed sent? | 1 | Pre-payment
562 | Will the living room curtains be sheer and blackout? | 4 | Post-installation
563 | Do you arrange installation for today? | 3 | Pre-payment
564 | Can you provide a price estimate based on dimensions? | 3 | Pre-payment
565 | Where is the office/warehouse/workshop? | 3 | Pre-installation
566 | Can you come to Falcon City? | 3 | Pre-payment
567 | Is there a replacement part for the rod? | 1 | No tag
568 | Are you able to do the installation this evening? | 4 | Pre-installation
569 | Where is your shop? | 2 | Pre-payment
570 | Is the remaining balance charged automatically to the card used for the deposit? | 3 | Pre-installation
571 | Can I still keep it today? | 1 | Pre-installation
572 | Is it possible to book for tomorrow? | 2 | Pre-payment
573 | Are you doing linen curtains? | 2 | Pre-payment
574 | Can we have sheer and curtain? | 4 | Pre-payment
575 | Why are we using WhatsApp instead of phone calls? | 3 | Pre-payment
576 | Can I get a final invoice? | 2 | Pre-payment
577 | Have the curtains been made to requirement? | 5 | Post-installation
578 | Do you have fabric samples? | 3 | Pre-payment
579 | Are these blackout curtains? | 1 | Pre-payment
580 | What time will you come? | 8 | Pre-installation
581 | Can you come to measure/visit my home? | 5 | Pre-payment
582 | Is this service free? | 3 | Pre-payment
583 | Can you give me a quote/estimate? | 5 | Pre-payment
584 | Are motorized curtains available? | 1 | Post-installation
585 | What is the best price you can offer? Do you offer any discounts? | 5 | Pre-payment
586 | Is there a person I can speak to who is not a bot? | 1 | Pre-payment
587 | Will there be a charge for a free measurements visit? | 7 | Pre-payment
588 | What time may we expect your team to arrive? | 6 | Pre-installation
589 | Where are the installation guys? | 3 | No tag
590 | Can I choose the fabric online? | 2 | Pre-payment
591 | Is this the best quotation? | 4 | Pre-installation
592 | Do you provide installation services? | 4 | Post-installation
593 | How fast can the work be completed? | 6 | No tag
594 | Do you offer services to remove old curtains and reinstall them in a new house with higher ceilings? | 4 | Post-installation
595 | When will you come for the inspection, measurement, and order placement? | 5 | Pre-installation
596 | Can we add fabric to shorten curtains that are too long? | 3 | Post-installation
597 | Do you fix holes or damage on tracks? | 2 | No tag
598 | Can I order only installation and tracks if I already have curtains? | 3 | Pre-installation
599 | Are your fabrics from your own in-house brand or do you sell other brands? | 4 | Pre-payment
600 | Are you coming to measure the windows today? | 1 | No tag
601 | Do you require full payment or just a deposit? | 5 | Pre-installation
602 | If we pay now, can you produce and install the curtains later? | 3 | Pre-installation
603 | Can I send a picture of the window to get an approximate estimate? | 3 | Pre-payment
604 | Do you accept other payment methods besides credit card? | 3 | Pre-payment
605 | Do you replace all hooks? | 3 | No tag
606 | Are they close? | 4 | Post-installation
607 | Can you please call them? | 3 | No tag
608 | How long does an order take once we choose the materials and agree quotation? | 5 | Pre-installation
609 | Is someone available to come and measure up a bedroom please? | 5 | Pre-payment
610 | Can you make it earlier? | 3 | Pre-installation
611 | What's the normal timeline then? | 2 | Pre-installation
612 | Which one is cheaper? | 3 | Pre-payment
613 | What is the cost for curtain cleaning | 1 | Post-installation
614 | Can you please share payment link please | 3 | Pre-payment
615 | I'd like to know a rough quote first please | 2 | Pre-payment
616 | Can I speak to a representative | 3 | No tag
617 | When can it be installed if I were to approve and pay today? | 4 | Pre-installation
618 | What's the logic for the difference? | 6 | Pre-payment
619 | How can we check and confirm the availability of your 72-hour express service? | 3 | Pre-installation
620 | Are you going to send? | 2 | Pre-installation
621 | Do you think that a heads up would have been right? | 6 | Pre-payment
622 | Give me more discount | 2 | Pre-payment
623 | Can u come to my home today for a measuring | 4 | Pre-payment
624 | How much time do they need once here? | 1 | Pre-payment
625 | Do you help with that? | 3 | Post-installation
626 | Can i change the timing to evening? | 6 | Pre-installation
627 | I have 2 orders, one is fixing now, what about second one? | 2 | No tag
628 | can't be this late | 2 | Pre-installation
629 | Can you send someone today | 3 | Pre-payment
630 | I'm confused... Why would there have been any charge over the original amount? | 4 | Post-installation
631 | who was this confirmed with? | 1 | Pre-payment
632 | Do you assist with removal and installation of old curtains if I place an order with you? | 3 | Pre-installation
633 | Can you book 7pm please? | 5 | Pre-installation
634 | Is 9:30 on Wednesday ok for you ? | 3 | Pre-installation
635 | Can you fit additional curtains for the dining room and living room? | 3 | Pre-installation
636 | When would be a good time next week for installation? | 3 | Pre-installation
637 | Can you reschedule to tomorrow or Monday evening? | 2 | Pre-installation
638 | Can you provide transportation for the installation team? | 3 | Pre-payment
639 | Can I change my installation date to Saturday? | 2 | Pre-installation
640 | What is the pricing like? | 2 | Pre-payment
641 | Do you cover Fujairah as well? | 1 | Pre-payment
642 | Why can't you complete the booking? | 5 | Pre-installation
643 | Can you let someone from the company call me? | 2 | Pre-installation
644 | Can you share a rough quote? | 3 | Pre-payment
645 | Is there someone who can call me? | 3 | Pre-installation
646 | Is Monday fine for installation? | 1 | Pre-installation
647 | Can you do a site visit today or tomorrow? | 3 | Pre-installation
648 | When will the technicians come? | 5 | Post-installation
649 | What brand of motors do you use? | 2 | Pre-payment
650 | Did your quotation include the fabric? | 3 | Pre-payment
651 | Can you deliver to my current house in Dubai? | 1 | Pre-installation
652 | What is happening with your company? | 3 | Post-installation
653 | Why are you texting me at 8:41? | 4 | Post-installation
654 | Can I get my curtains now? | 3 | Pre-payment
655 | What kind of coordination is this? | 2 | Pre-installation
656 | How long do I have to wait? | 5 | Post-installation
657 | If I place the order today, what's the earliest date the curtains can be ready? | 2 | Pre-installation
658 | Do you work on weekends? | 1 | Post-installation
659 | Do you have an Instagram page? | 2 | Pre-payment
660 | Can you come earlier for installation? | 1 | Pre-installation
661 | Can you install on Friday, 20 November? | 3 | Pre-installation
662 | Do you provide on-site styling, including bed styling and decorative arrangements? | 3 | Pre-payment
663 | How soon can you visit the property for a styling consultation? | 4 | Pre-payment
664 | Can you share examples of similar completed projects? | 3 | Pre-payment
665 | Do you send someone to check the place before ordering? | 3 | Pre-payment
666 | Do you do installations? | 4 | Post-installation
667 | Can you do a specific date? | 3 | Pre-installation
668 | When will they be here? | 3 | Post-installation
669 | Do you have a team in place? | 5 | Post-installation
670 | Can you assist with some curtains? | 3 | Pre-payment
671 | What is the approximate cost? | 5 | Pre-payment
672 | Do you come at a specific time like 12pm to pick up? | 2 | Pre-installation
673 | Can we send samples for verification? | 3 | Pre-payment
674 | How can I contact customer service? | 3 | Pre-installation
675 | Do you do curtain relocation? | 3 | Pre-payment
676 | Do you have a time for installation? | 2 | Pre-installation
677 | Are you coming to put the curtains today? | 2 | Pre-installation
678 | What is your price list? | 3 | Pre-payment
679 | Can you reschedule for a later time or next week? | 2 | Pre-payment
680 | Did payment confirm installation on a specific date? | 3 | Pre-installation
681 | Do you have draped type pictures? | 2 | Pre-payment
682 | Do you have sheer designs like this? | 6 | Pre-payment
683 | Will I get the product after payment? | 4 | Pre-payment
684 | Do you have a showroom to see curtains in full size? | 5 | Pre-payment
685 | Do you sell sound proof curtains? | 2 | Pre-payment
686 | Are all your curtains polyester? I'd like linen. | 4 | Pre-payment
687 | Can we get a specific time in the morning like 9:30 AM? | 3 | Pre-installation
688 | I will ship to my country so I don't need visit or installments. | 4 | Pre-payment
689 | Do you have any pictures from this grey after installation? | 3 | Pre-installation
690 | What is the difference between each fabric/type? | 4 | Pre-payment
691 | Will the team call us in advance regarding their arrival time? | 4 | Pre-installation
692 | Can you contact me on WhatsApp? | 1 | Pre-payment
693 | Do you do electric motors and motorized curtains? | 4 | Pre-payment
694 | Can you recommend a place to purchase sound proof curtains? | 7 | Pre-payment
695 | Will they have curtain sample materials with them? | 2 | Pre-payment
696 | Can you share a quotation first? | 2 | Pre-payment
697 | Is there a discount on the prices? | 3 | Pre-payment
698 | Can someone come to measure and bring the materials? | 5 | Pre-payment
699 | Can we schedule an installation on November 3rd in the morning? | 5 | Pre-installation
700 | Is it possible to install on Tuesday? | 4 | Pre-installation
701 | Can I have a quotation? | 5 | Pre-payment
702 | Can we schedule a visit for next Wednesday? | 4 | Pre-payment
703 | Can I have someone come visit for curtain material/measurements? | 2 | Pre-payment
704 | What is your price for [type/size/location] curtains? | 4 | Pre-payment
705 | Can I get a discount? How much is the final price? | 3 | Pre-payment
706 | Is there an update on my order/status? | 3 | Pre-installation
707 | When will the team be here for installation/measurements? | 5 | Pre-installation
708 | Do you offer [specific type of] blinds/curtains? | 4 | Pre-payment
709 | Do you offer motor repair/installation for existing blinds? | 2 | Post-installation
710 | How do you accept payment? What are the terms? | 2 | Pre-installation
711 | What is the delivery/installation time? | 2 | Pre-installation
712 | Is delivery/installation included in the price? | 3 | Pre-payment
713 | Is there a site survey/home visit fee? | 4 | Pre-payment
714 | What materials do you use for blackout/light filtering? | 2 | Pre-payment
715 | Do you offer payment links/plans? | 4 | Pre-installation
716 | How do you calculate pricing (per meter/total)? | 4 | Pre-payment
717 | Do you offer free home visits? | 2 | Pre-payment
718 | Are you available to come today? | 1 | Pre-installation
719 | When are you arriving? | 3 | Pre-installation
720 | Is this channel monitored by a person? | 3 | Pre-installation
721 | Can we get an approximate quote? | 5 | Pre-payment
722 | Do you have blackout blinds and what colours are available? | 3 | Pre-payment
723 | When will the installation take place? | 2 | Pre-installation
724 | Do you have curtain boxes to hide rails (without changing the curtains)? | 1 | Pre-payment
725 | Do you sell velvet fabric? | 2 | Pre-payment
726 | How can I support/repair existing curtains rather than buying new ones? | 5 | Post-installation
727 | Where is your shop/catalogue for roller blinds? | 3 | Pre-payment
728 | Do you only offer sheer fabric without blackout? | 2 | Pre-payment
729 | Is the 50% deposit included in that price or extra? | 2 | Pre-installation
730 | Can I cancel my order and get a full refund? | 2 | Pre-installation
731 | Do you purchase/sell blinds and sheers from your stock? | 3 | Pre-payment
732 | What is your rate for sheer curtain installation? | 4 | Pre-payment
733 | Can we add child safety locks to our curtains? | 3 | Pre-payment
734 | Can I see a link to pay the deposit? | 5 | Pre-installation
735 | Where are you located in Dubai? | 2 | Pre-payment
736 | What do I need to confirm for my booking? | 1 | Pre-installation
737 | Can you speak to Emaar about getting a permit? | 3 | Pre-payment
738 | Is there chiffon fabric available? | 2 | Pre-payment
739 | Do you have pictures of the rails you sell? | 1 | Pre-payment
740 | How much is your price for standard/basic fabric? | 3 | Pre-payment
741 | Can I see a preliminary quote based on my measurements? | 2 | Pre-payment
742 | Why has my appointment time changed? | 6 | Pre-installation
743 | Who will install my curtains? Which team should come? | 4 | Pre-installation
744 | I would like to arrange a removal visit on Oct 30 and installation on Oct 31. | 2 | Pre-installation
745 | Can you send the technician who had a good experience with me before? | 5 | Pre-installation
746 | Can Shoeb come tomorrow evening? | 1 | Pre-installation
747 | What discounts can you offer compared to online prices? | 3 | Pre-payment
748 | I received a faulty product; every one has broken. | 3 | Post-installation
749 | Do you sell rails only if I already have curtains? | 3 | Pre-payment
750 | I need to shorten my curtains. | 4 | Post-installation
751 | Do you provide EMIRATES ID of the installer? | 1 | Pre-installation
752 | Do you offer a free site visit / measurement service? | 6 | Pre-payment
753 | What natural fabrics do you have (e.g., cotton, linen)? | 2 | Pre-payment
754 | What is the lead time for ordering and fitting? | 2 | Pre-installation
755 | Can we reschedule the installation to a specific date/time? | 2 | Pre-installation
756 | Is there a discount available for this sale / mishap? | 3 | Pre-payment
757 | Can you provide a quotation for the specified curtains? | 4 | Pre-payment
758 | Will someone call me to confirm the visit or fix an issue? | 2 | No tag
759 | Do you sell rails individually? | 1 | Pre-payment
760 | Can I pay by cash? | 3 | No tag
761 | Do you offer motorised curtains? | 3 | Pre-payment
762 | Can you send photos of finished products or samples? | 3 | No tag
763 | Is there another time that they can visit? | 3 | Pre-installation
764 | Do you provide support in dismantling, adjusting and rehanging the curtains? | 3 | Post-installation
765 | Can your specialist do the visit online? | 2 | Pre-payment
766 | Was this quotation with or without the fabric cost? | 3 | Pre-payment
767 | What are the approximate prices? | 5 | Pre-payment
768 | Can we cancel just for two rooms/units? | 3 | Pre-installation
769 | Can I book an appointment on Friday if I pay today? | 5 | Pre-installation
770 | When will the installers arrive? | 4 | Post-installation
771 | Will the team call me when they arrive at my building? | 3 | No tag
772 | Do you make pelmet boxes for existing curtains? | 2 | No tag
773 | Could you please send me the exact legal company name, trade license expiry date, and technician's contact details to get a building permit? | 3 | No tag
774 | Can we reschedule our appointment to after 3 p.m.? | 3 | Pre-installation
775 | Can we come in the morning any day for installation? | 3 | Pre-installation
776 | Do you offer a discount on the final bill if I pay in full? | 3 | Pre-payment
777 | Are there manual and motorized curtain options for these dimensions (4.5m wide × 3m high)? | 1 | Pre-payment
778 | Could you give me an estimate of the price for curtains and sheers in my living room and bedroom? | 4 | Pre-payment
779 | Can someone meet me at the store to show me curtain options? | 1 | Pre-payment
780 | Could we book the installation for next Wednesday? | 2 | Pre-installation
781 | Is the quotation including track, installation, and VAT? | 2 | Pre-payment
782 | Why is the side one more expensive? | 2 | No tag
783 | How do I complete the other 50% of the payment? | 5 | Pre-installation
784 | Can you come at a different time slot (e.g., morning, afternoon, late evening)? | 3 | Pre-installation
785 | Can you send pictures or a video of the products (curtains/blinds/battery options)? | 4 | Pre-payment
786 | Why do I need building authorization for my apartment? | 3 | Pre-installation
787 | Is there a discount available if I confirm the order today? | 4 | Pre-payment
788 | What is the price for specific sizes or electric options? | 4 | Pre-payment
789 | Can you install the curtains without drilling tiles? | 2 | Pre-installation
790 | Can we request a team to come from your address instead of visiting us? | 4 | Pre-payment
791 | Do you provide free home visits for measurement? | 3 | Pre-payment
792 | Can I get a quote for curtains (supply and installation)? | 3 | Pre-payment
793 | Can someone come to visit my house today/tomorrow/at a specific time? | 9 | Pre-installation
794 | Are the quotes valid/refreshed? Can you send a new link? | 5 | Pre-payment
795 | Do you sell/install wooden blinds? | 5 | Pre-payment
796 | Can I get samples of fabrics/can you show me pictures? | 8 | Pre-payment
797 | Is the material brought to the site visit? | 3 | Pre-payment
798 | Do you offer discounts/promotions on quotes? | 3 | Pre-payment
799 | Can I pay via WhatsApp/link/what are the payment methods? | 5 | Pre-installation
800 | Do you take back old/sold curtains? | 2 | No tag
801 | Who is the supervisor on site / do you bring samples? | 2 | Pre-installation
802 | Do you offer cleaning or dry cleaning services for your curtains? | 2 | No tag
803 | Do you offer this service in Sharjah? | 2 | Pre-payment
804 | Do you offer wall-hole patching after removing curtains and tracks? | 2 | No tag
805 | Do you have prices for curtain installation and tracks? | 4 | Pre-payment
806 | Do you offer motorized curtains that can be controlled via an app? | 2 | Pre-installation
807 | Do you offer a discount on installation? | 4 | Pre-payment
808 | Is the home visit free to get measurements? | 3 | Pre-payment
809 | Can you send pictures of pelmet work and cost? | 2 | Pre-payment
810 | Will the team come tomorrow? | 2 | Pre-installation
811 | What time will the team arrive? | 6 | Pre-installation
812 | Can you change the appointment time? | 4 | Pre-installation
813 | What time can you visit for measurements today? | 5 | Pre-installation
814 | Do you remove and reinstall curtains at another property? | 2 | No tag
815 | Is drilling allowed in my building? | 2 | Pre-installation
816 | What is the price for plain beige blackout curtains including track and installation? | 2 | Pre-payment
817 | Can you apply a 30% or higher discount to this quote? | 3 | Pre-payment
818 | Do you need payment before installation? | 3 | Pre-installation
819 | Can someone visit my office/company today for measurements? | 3 | Pre-payment
820 | Will they adjust the rail to fit another one without extra holes? | 1 | No tag
821 | Can you check immediately? | 2 | Pre-installation
822 | Is tomorrow available? | 1 | Pre-payment
823 | How much is this fabric? | 2 | Pre-payment
824 | Are they coming to measure/install? | 5 | Pre-payment
825 | Is it possible tomorrow afternoon/evening? | 7 | Pre-payment
826 | Can you hold on this for a while? | 6 | Pre-installation
827 | What are the starting prices/price range for curtains (blackout/sheer)? | 1 | No tag
828 | How do I schedule a slot? | 2 | Pre-payment
829 | Do you have slots after 5pm on Thursday? | 6 | Pre-payment
830 | Can you give me an estimate of price per blind and material? | 2 | Pre-payment
831 | Do you have alternative fabrics/options? | 2 | Pre-payment
832 | Can we make the appointment on the 28th? | 2 | Pre-payment
833 | Is there a reservation period/deposit required before booking? | 3 | Pre-installation
834 | Is there no earlier slot today available? | 4 | Pre-payment
835 | How long will the vinyl/plastic smell last on your blackout roller blind? | 1 | No tag
836 | Do you have an alternative to your blackout blinds? | 2 | Pre-payment
837 | Do you save card details when paying online? | 3 | Pre-installation
838 | Can you book them to come on Tuesday for measurements? | 3 | Pre-installation
839 | How much does it cost to repair a curtain/fitment issue? | 2 | Post-installation
840 | Do you work with Somfy curtains/motors? | 1 | No tag
841 | How long is the warranty for the previous order/product? | 2 | Post-installation
842 | Can I get a discount since we are ordering for 2 apartments/recommending friends? | 2 | Pre-payment
843 | When will they install the new curtains/finish installation? | 2 | Pre-installation
844 | Can you come at 6:30/8pm/evening? | 3 | Pre-installation
845 | Which set and type are we talking about? | 1 | No tag
846 | If it doesn't block the light completely, could I have bought an easier one for a quarter of your price? | 3 | Pre-payment
847 | The motor rail isn't working; can you fix it? | 1 | Post-installation
848 | How long has the issue been going on or when is the visit? | 4 | Post-installation
849 | Is it possible to get installed over the weekend (Saturday/Sunday)? | 2 | Pre-installation
850 | Hello I would like to inquire about curtain cleaning service | 6 | Post-installation
851 | Is this wave pleat? | 2 | Pre-payment
852 | Could you please bring samples to have similar results as per below | 2 | Pre-payment
853 | Is there a difference in cost between options/fabrics? | 6 | Pre-payment
854 | Please let me know if you managed to get me discount | 3 | Pre-payment
855 | When I try to call your customer service I get disconnected? | 1 | Post-installation
856 | Is there a showroom we can visit? | 2 | Pre-payment
857 | How much time will you take to finish/install? | 2 | Post-installation
858 | Is there an issue with my order/booking not confirmed yet? | 1 | Pre-installation
859 | Do you provide a payment link? | 3 | Pre-payment
860 | How fast can you install? | 4 | Pre-installation
861 | What is the full price for curtains and installation for both rooms, please? | 2 | Pre-payment
862 | How long would it take to have them installed/made? | 2 | Pre-installation
863 | Do you offer move and setup and cleaning? | 4 | No tag
864 | Do you also have ready-made curtains? | 2 | Pre-installation
865 | Why isn't the item available/What is not available? | 4 | Post-installation
866 | Can I reschedule the installation for tomorrow? | 3 | Pre-installation
867 | Would it be possible to change the day/date/time? | 2 | Pre-installation
868 | Can you arrange a home visit to discuss prices, conditions, and fabrics? | 4 | Pre-payment
869 | Are you able to provide motorized curtain installation compatible with smart home apps like Alexa? | 3 | Post-installation
870 | Is it possible to schedule a visit at an earlier time or during the evening/weekend? | 5 | Pre-installation
871 | How long does a visit take and when can my team arrive? | 3 | Post-installation
872 | Can you send a quote for curtains and blinds? | 2 | Pre-payment
873 | Do you offer discounts or special pricing on your products? | 2 | Pre-payment
874 | What fabric options do you have? Do you carry only natural fibers like linen and cotton? | 2 | Pre-payment
875 | Can you arrange for a revisit to address installation issues or confirm availability of specific fabrics? | 2 | Post-installation
876 | Will you bring fabric samples with the team for me to choose from? | 3 | Pre-payment
877 | Do you offer services for moving curtains or re-installing them in a new location? | 2 | Pre-payment
878 | Is there an extra cost for installation speed or specific delivery times (e.g., same day)? | 4 | Pre-installation
879 | How much will it take to install the blinds/curtains? | 3 | Pre-installation
880 | Can I pay cash for the installation? | 4 | Pre-installation
881 | Will your representative/technician come today? | 8 | Post-installation
882 | How long will the installation team be at my place? | 6 | Post-installation
883 | Do you have products available in this location (e.g., Dubai Creek, Auh, Damac Lagoons)? | 3 | Pre-payment
884 | Can you fix/cut/adjust the curtain length or size? | 2 | Post-installation
885 | Can you do the installation by a specific time (e.g., 12 PM, 5 PM)? | 3 | Pre-installation
886 | Can you offer a discount? | 3 | Pre-payment
887 | How much does the smart home integration cost? | 3 | Pre-payment
888 | Do you have images/videos/pictures of the fabric styles/options? | 2 | Pre-payment
889 | Can I get a quote before the visit? | 3 | Pre-payment
890 | When can you schedule a visit for measurements or installation? | 7 | Pre-installation
891 | Do you need permission/permit to enter my apartment? | 2 | Post-installation
892 | Will you cancel my order and refund if you cannot install on time? | 3 | Post-installation
893 | Can we reschedule? | 2 | Pre-installation
894 | Can I schedule for Monday morning? | 2 | Pre-installation
895 | Do you need a gate pass? | 2 | Post-installation
896 | Can we book once I have been handed over the apartment? | 10 | Pre-payment
897 | What are the prices for curtains? | 3 | Pre-payment
898 | Is there a double-track system option? | 3 | Pre-installation
899 | Do you have blackout material/lining? | 2 | Pre-payment
900 | Can you come for a home visit? | 6 | Pre-installation
901 | Is there an evening slot available? | 5 | Pre-installation
902 | Can you provide pictures of curtain installations? | 4 | Pre-installation
903 | Is there a discount for larger orders? | 4 | Pre-payment
904 | When can you come today? | 3 | Pre-installation
905 | Can we schedule a meeting for today? | 4 | Pre-installation
906 | Is the discount correct? | 5 | Pre-payment
907 | Will you provide pictures or samples before buying? | 2 | Pre-installation
908 | Is there a sale going on? | 4 | Pre-payment
909 | When do you have available slots for the appointment? | 3 | Pre-installation
910 | What happened regarding installation new date? | 2 | Pre-installation
911 | Can you install them tomorrow? | 3 | Pre-installation
912 | Please send available slots. | 3 | Pre-installation
913 | When could the curtains be installed? | 2 | Pre-installation
914 | Can you install a curtain for one guest room by Thursday? | 1 | Pre-installation
915 | When did my warranty end? | 1 | Post-installation
916 | Could we schedule a visit for fabric selection on this Saturday at 4:30 pm? | 1 | Pre-installation
917 | I think in the evening if today or tomorrow morning, or let me know when your rep schedule is available. | 4 | Pre-installation
918 | Hello, good afternoon. I would like to inquire about curtain installation. Would you be able to assist? | 3 | Pre-payment
919 | Is ur person coming? | 1 | Post-installation
920 | Have you sent me the contract or payment link yet? | 1 | Pre-payment
921 | How long does installation take? | 2 | Pre-installation
922 | How much will it cost? | 4 | Pre-payment
923 | Do you offer moving and setup services for existing curtains? | 4 | Pre-installation
924 | Do you have other time slots available? | 6 | Pre-installation
925 | Is someone coming today? | 1 | Post-installation
926 | Can you compare the prices of American Pleat and Wave styles? | 2 | Pre-payment
927 | What are your average starting prices? | 3 | Pre-payment
928 | How much is the motor for the curtains? | 1 | Post-installation
929 | Is there anyone who can tell me about this? | 4 | No tag
930 | Can I pay with a card today? | 3 | Post-installation
931 | Do you offer home styling only, without purchasing new furniture? | 5 | Pre-payment
932 | Are you available to install tomorrow/Thursday/Friday/Saturday/Sunday? | 5 | Pre-installation
933 | What is the price per pelmet box of approx 2 meters? | 3 | Pre-payment
934 | Do you work later today or tomorrow? | 4 | Pre-installation
935 | Do you make sheer blinds, specifically natural materials like linen? | 4 | Pre-payment
936 | Hello, how are you? | 3 | Pre-payment
937 | I want the right curtain panel to come over the left curtain panel (opening from the middle). Do you do this? | 1 | Pre-installation
938 | I think there was a very similar best seller available. Do you have it? | 7 | Pre-installation
939 | What did I had picked? It was quite a bit more beige. | 2 | No tag
940 | Will there be any noise? | 1 | Pre-payment
941 | Can you match these specific selections/designs? | 3 | Pre-payment
942 | Can you arrange an Emaar access permit for the installation team? | 2 | Pre-installation
943 | Do you work during weekdays? | 4 | Pre-installation
944 | Do you have curtain samples available to check? | 5 | Pre-payment
945 | Can you send me the invoice for the curtains? | 8 | Pre-payment
946 | Send someone for installation named Sridhar. | 1 | Pre-installation
947 | Can you share estimates/quotes for the services offered? | 4 | Pre-payment
948 | Do you have stock? | 3 | Pre-payment
949 | How much for installation only? | 2 | Pre-installation
950 | Will there be additional costs for fixing the length/fullness of curtains or switching pleats? | 3 | Post-installation
951 | Can you call me back/send a phone number? | 2 | Pre-payment
952 | How long will it take to get the curtains if we visit today? | 3 | Pre-payment
953 | Can the company contact customers via phone call on the WhatsApp number provided? | 2 | No tag
954 | Are they late? | 4 | Post-installation
955 | Could it please get fixed? | 4 | Post-installation
956 | So whats the price without the black out | 1 | Pre-payment
957 | a team member be busy all day | 4 | No tag
958 | Are the sheers ready? | 2 | Post-installation
959 | What are the styling fees and how are they calculated? | 4 | Pre-payment
960 | Do you relocate curtains and blinds to new apartments? | 3 | Pre-payment
961 | Can the blackout curtain in the middle room be made narrower? | 3 | Pre-installation
962 | Do you charge extra for errors in measurement or delays? | 3 | Pre-installation
963 | Do you have the rechargeable Somfy motor? | 2 | Pre-payment
964 | Please share proof of authorization for payment from my personal account. | 5 | Pre-payment
965 | Did I receive the new replacement part? | 2 | Post-installation
966 | Do you have a catalogue for fabrics and motors? | 6 | No tag
967 | Can you send pictures of both styles? | 5 | Pre-payment
968 | Are you available on Thursday evening or Saturday morning? | 5 | Pre-installation
969 | Will you be coming in a truck for the delivery? | 5 | No tag
970 | Do you have Arabic speakers on the team? | 3 | No tag
971 | Are there orange sheer curtains available? | 7 | Pre-payment
972 | What color palette and curtain options do you have for the bedroom and living room? | 2 | Pre-payment
973 | Can you tell me about the different motor brands and models available (Wi-Fi, hub, battery power)? | 3 | Pre-installation
974 | What is the average cost for a 2 bedroom and one living room? | 6 | Pre-payment
975 | How do I know which color corresponds to this code/image? | 2 | Pre-payment
976 | Are you running the 30% off flash sale offer still? | 3 | Pre-payment
977 | What material is the backing made of (is it PVC)? | 3 | Pre-payment
978 | Can you provide an update on my order/status? | 3 | Pre-installation
979 | If not then Monday if there is availability? | 3 | Pre-installation
980 | Is the fabric available in different colors/materials? | 3 | Pre-payment
981 | I have a pet and kids, what fabric do you recommend? | 5 | Pre-payment
982 | Can I get a quotation/updated invoice/receipt? | 2 | Pre-payment
983 | Do you send automated reminders late at night or on weekends? | 1 | No tag
984 | Can you share photos of the different curtain types/designs? | 2 | Pre-payment
985 | Can your team continue remaining work on Wednesday at 1pm? | 2 | Pre-installation
986 | What is your trade licence number? | 1 | Pre-payment
987 | Can you install without me being there (I can provide a code)? | 2 | Pre-installation
988 | Did you record my previous measurement and fabric choice? | 2 | No tag
989 | Your team needs to steam the curtains in other bedrooms after previous untsllation. Can you inform your team so all work is completed properly this time. | 3 | Post-installation
990 | Can you match that price? | 3 | Pre-payment
991 | Do you have photos for both types/designs? | 5 | Pre-payment
992 | Can you reschedule if you cannot arrive by the requested time? | 3 | Pre-installation
993 | Can you send an offer letter now so I can try to schedule for the weekend? | 2 | Pre-payment
994 | Can you come on Thursday? | 2 | Pre-installation
995 | My new curtain doesn't close all the way. Can you check what happened in between? | 3 | Post-installation
996 | Will your team come today, Tuesday 17 of November at 3pm? | 4 | Pre-installation
997 | Was the curtain installed in the bedroom? | 2 | Post-installation
998 | Can we confirm the Saturday slot? I have to confirm the work permit. | 2 | Pre-installation
999 | Can you do curtains similar to these images? | 4 | Pre-payment
1000 | Why did the fabric used for Bedroom 1 and Bedroom 2 change? | 3 | Pre-installation
1001 | Tell me about the fabrics, prices, and videos of previous installations. | 7 | Pre-payment
1002 | Can I please have a contact person's name? | 3 | Pre-payment
1003 | I'm sorry, but can your installation team come on Thursday instead please? | 2 | Pre-installation
1004 | Hello, just confirming team is coming. What is their phone number? | 3 | Pre-installation
1005 | Please confirm the schedule when you will come back to install; it should be no later than Friday. | 3 | Pre-installation
1006 | Is there any time in between? | 6 | Pre-installation
1007 | Could you let me know what day they are coming to install the curtains? | 3 | Pre-payment
1008 | I saw there is a discount on your website. How much would it be to install 2x3M blackout curtains? | 4 | Pre-payment
1009 | Could you send them (photos/quotes) please? | 1 | Pre-payment
1010 | My next available time is Friday 20th when I move into the house. Not before 10 and not after 4. | 2 | Pre-installation
1011 | Is this quote for sheer and curtains and blackout? | 5 | Pre-payment
1012 | I want the quote, but total cost is 3.5k. | 2 | Pre-payment
1013 | Can you remove the sheer curtains? | 4 | Post-installation
1014 | What would wave style cost? | 2 | Pre-payment
1015 | Did they visit already? | 1 | Pre-installation
1016 | They made a quote too. What are the details? | 6 | Pre-payment
1017 | Can you please share cost estimate for 2 rooms (sizes approximately 38.80 and 28.50)? | 3 | Pre-payment
1018 | Do you do stair carpets? | 1 | Pre-payment
1019 | What is the cheapest option for curtains/blinds? | 1 | Pre-payment
1020 | Can you give me a call? | 4 | No tag
1021 | I will need a different date and time. | 3 | Pre-installation
1022 | How early can I get a home visit to Dubai Creek? | 6 | Pre-payment
1023 | Is a 10% discount acceptable if I previously received a better one? | 3 | Pre-payment
1024 | Are the plastic parts/wall fixings still covered if purchased a year ago? | 4 | Post-installation
1025 | Do the curtains touch the floor and is that intended? | 2 | Post-installation
1026 | Can I get a permit/access link? | 3 | Pre-payment
1027 | Can you provide your best quotation separately for different items (blackouts, sheers, blinds)? | 3 | Pre-payment
1028 | What's the price range for this product? | 2 | Pre-payment
1029 | Do you have availability on specific dates/times (e.g., Friday 20th, Saturday 21st, Monday morning, next week)? | 5 | Pre-installation
1030 | What are the prices for specific fabrics/sizes/rooms (e.g., sheer, blackout, 1 bedroom, 6 rails)? | 6 | Pre-payment
1031 | Can you update me on the team coming to fix an issue? | 6 | Post-installation
1032 | What time will they be there today? | 3 | Pre-installation
1033 | Can you send photos of the installation? | 2 | Pre-installation
1034 | Will update you tomorrow regarding access. | 4 | Post-installation
1035 | Can you send me a link to the colour? | 2 | Pre-payment
1036 | Did the previous visitor take the fabric with them? | 2 | No tag
1037 | Is there a visit scheduled for this afternoon? | 4 | Pre-installation
1038 | Is there a delivery or pick-up service? | 5 | Pre-payment
1039 | Do you deliver to my location (UK/other country)? | 5 | Pre-payment
1040 | What specific appointment time slots are currently available today and tomorrow for booking? | 11 | Pre-payment
1041 | How much longer can we wait for a response? | 5 | Pre-installation
1042 | Is there a person in your company who is professional? | 3 | Pre-payment
1043 | Will it charge me if I do not buy the curtain after they measure and quote? | 3 | Pre-payment
1044 | Can you provide estimate cost | 3 | Pre-payment
1045 | Please ask your company owner to call me if you want any payment | 10 | Pre-payment
1046 | Are you doing this on purpose | 3 | Pre-installation
1047 | Can you replace the full mechanism for the blind? | 3 | Pre-installation
1048 | Who is the driver name? | 3 | Post-installation
1049 | Do you have curtains that block noise (soundproof)? | 3 | Pre-payment
1050 | What is the earliest appointment available tomorrow? | 1 | Pre-payment
1051 | Can you show me photos of the curtains/options? | 2 | Pre-payment
1052 | I have already paid in full; please send the invoice. | 2 | Pre-installation
1053 | What are the available time slots for Saturday? | 7 | Pre-installation
1054 | What are your available installation times? | 4 | Pre-installation
1055 | Do you accept refunds for hooks and setting costs if service is lacking? | 3 | Pre-installation
1056 | Are we going to a new house now? (I might not move) | 2 | Pre-payment
1057 | What is the final price after discounts/flash sales? | 4 | Pre-payment
1058 | Does the company offer free consultation visits for fabric samples and measurements? | 2 | Pre-payment
1059 | What is the standard installation timeframe after payment confirmation? | 3 | Pre-installation
1060 | Do customers receive a booking confirmation shortly after scheduling a visit? | 3 | Pre-installation
1061 | Can the company accept new installation orders immediately or are there busy periods? | 4 | Pre-installation
1062 | How does the discount structure work based on the total order value? | 4 | Pre-payment
1063 | Does the company cover delivery for alteration services to a different location? | 1 | Post-installation
1064 | Are there specific restrictions on what type of alterations can be performed on existing curtains? | 3 | Post-installation
1065 | What types of products does the company sell (e.g., flooring, motorization)? | 3 | Pre-payment
1066 | How are customers notified when the installation team is en route? | 3 | Post-installation
1067 | How can a customer track their order status? | 3 | Pre-installation
1068 | Are there additional costs for moving existing curtains from one location to another? | 3 | Post-installation
1069 | What are the typical visiting time slots offered by the team? | 2 | Pre-installation
1070 | How does the company handle a delay in a scheduled visit? | 3 | Post-installation
1071 | What is the policy for handling complaints about fabric quality issues like undefined waves? | 1 | Post-installation
1072 | Does the company offer discounts or special offers on quotations? | 6 | Pre-payment
1073 | Is a free consultation visit offered to customers before providing a final quotation? | 2 | Pre-payment
1074 | What specific information is required to book a visit or arrange an installation? | 4 | Pre-payment
1075 | How does the company handle situations where the scheduled team cannot attend due to emergencies? | 2 | Post-installation
1076 | How long does the entire process usually take, from measurement and fabric selection to installation? | 3 | Pre-payment
1077 | Would it be possible just to have the upstairs curtains delivered but not yet the downstairs ones? | 4 | Pre-installation
1078 | Do you work on Sundays? | 3 | Pre-payment
1079 | What is the status of my order? | 2 | Pre-installation
1080 | Is your team confirmed for today? | 4 | Pre-installation
1081 | Can someone contact me? | 2 | Pre-payment
1082 | Is it possible to change the date to Tuesday or Wednesday 6pm? | 3 | Pre-installation
1083 | Do you want the new address or old addresses | 2 | Pre-payment
1084 | What time installation today? | 3 | Pre-installation
1085 | Will the work be completed in the same day? | 3 | Pre-installation
1086 | Where are the samples? | 1 | Pre-payment
1087 | Can you tell me the approximate cost please | 3 | Pre-payment
1088 | Please I need to reschedule for tomorrow | 1 | Pre-installation
1089 | Can we schedule the visit to install the curtains for Friday? | 3 | Pre-installation
1090 | Do you supply a concealed ceiling track for Wave style curtains? | 3 | Pre-payment
1091 | Can we see fabric samples on-site or visit the showroom? | 6 | Pre-payment
1092 | Are the curtains machine washable? | 3 | Post-installation
1093 | Can we change the curtain style or fabric type (e.g., from Sheer to Wave Style)? | 5 | Pre-installation
1094 | Is it possible to install without drilling holes in the ceiling? | 2 | Pre-installation
1095 | Can we reschedule the installation for a different day or time (e.g., after 4pm/5pm)? | 2 | Pre-installation
1096 | What payment options do you accept (bank transfer, cheque, online link)? | 2 | Pre-payment
1097 | What brand and country is the motor from? | 1 | No tag
1098 | Can we get a discount on the quote? | 4 | Pre-payment
1099 | Can we see a video or picture of how the curtains can be removed/dried-cleaned? | 4 | Post-installation
1100 | Do you supply/install gypsum ceiling pockets to hide the track? | 4 | No tag
1101 | Are the blackout curtains fully light blocking (100%)? | 5 | Pre-payment
1102 | What are the available fabric collections/styles (e.g., American, Wave)? | 4 | Pre-payment
1103 | Can you send someone to fix/install the curtain? | 4 | Post-installation
1104 | Can you arrange a callback? | 4 | Pre-installation
1105 | Is there a designer discount available? | 4 | Pre-payment
1106 | When do the curtains come? | 2 | Pre-installation
1107 | Are there fabrics available in stock and what date can they be fitted? | 6 | Pre-installation
1108 | Do you refund for failed installation attempts? | 2 | Post-installation
1109 | How can we expect to rectify an incorrect quote? | 3 | No tag
1110 | Can you send a payment link for the remaining balance? | 2 | Pre-installation
1111 | Is the installation team on their way? | 3 | Post-installation
1112 | Why does it take so long? | 2 | Pre-installation
1113 | When can I expect an update? | 2 | Pre-installation
1114 | Is the new confirmation price correct or are you charging double? | 3 | Pre-payment
1115 | Can someone come for a site visit to check the curtains? | 7 | Pre-installation
1116 | Do you have fabrics available for order? | 4 | Pre-payment
1117 | Why is the price double what I expected? | 5 | Pre-payment
1118 | Is the motor included in the quote for the ground guest room? | 2 | Pre-payment
1119 | Can I book a free inspection? | 4 | Pre-payment
1120 | Are your team members aware of this issue? | 4 | Pre-payment
1121 | Do you offer installation appointments for fitting curtains? | 5 | Pre-installation
1122 | What is the difference between Soho blackout and other brands? | 4 | Pre-payment
1123 | Is there a cost to fit a repaired new curtain after repair? | 2 | Post-installation
1124 | Can I book a home visit for measurements and fabric selection? | 2 | Pre-payment
1125 | Is Monday at 3pm still open for appointment? | 4 | Pre-installation
1126 | Can we negotiate the price? | 4 | Pre-payment
1127 | What is the sheer composition? | 2 | Pre-payment
1128 | Can we calculate the price for bedroom curtains as well? | 8 | Pre-payment
1129 | Are you coming for the appointment? | 7 | Pre-installation
1130 | Can we schedule for tomorrow? | 2 | Pre-installation
1131 | Do you offer a refund or take back the curtains? | 3 | Post-installation
1132 | Can you share the fabric samples with me via email or chat? | 2 | Pre-payment
1133 | Are these curtains suitable for bedrooms? | 1 | Pre-payment
1134 | Can I have someone from your team visit me soon? | 3 | Pre-installation
1135 | Will you arrange for my existing curtains to be taken across when moving? | 5 | Pre-installation
1136 | Can you fix my existing curtains? | 2 | Post-installation
1137 | Will the installation happen between 2:30 and 3:30 today? | 3 | Pre-installation
1138 | Can you give advice on blinds? | 3 | Pre-payment
1139 | Is there any change to the last quote? | 3 | Pre-installation
1140 | When will you arrange the rest of the order? | 3 | Pre-installation
1141 | Who selected the materials for this project? | 6 | Pre-installation
1142 | Are all these curtains cotton & polyester blends? | 2 | Pre-payment
1143 | Can you proceed using the same sheer curtain material as other rooms? | 4 | Post-installation
1144 | Do you have blackout curtains for bedrooms? | 2 | Pre-payment
1145 | Can they arrive sooner? | 2 | Pre-installation
1146 | If building management accepts it, can you provide the item after payment? | 2 | Pre-installation
1147 | Can I lock a provisional date? | 5 | Pre-installation
1148 | Are these remote control and Alexa control curtains? | 1 | Pre-payment
1149 | What is the rough cost for remote control and Alexa controlled curtains? | 3 | Pre-payment
1150 | Do you need to arrange a meeting at our head office to review curtain samples? | 7 | Pre-payment
1151 | Can they call me when they have updates? | 3 | Post-installation
1152 | Is a 50-50 split okay or can you try for an additional discount? | 5 | Pre-payment
1153 | Can you arrange access with Emaar for installation on a specific date and time? | 3 | Pre-installation
1154 | When can I book a visit to my apartment for curtains? | 8 | Pre-payment
1155 | But if anything, I want a refund. | 6 | Post-installation
1156 | Can you apply a 30% discount as advertised? | 3 | Pre-payment
1157 | Can they call me 30 minutes before they arrive? | 2 | Pre-installation
1158 | Sir, can you please double check the balance invoice amount? | 3 | Post-installation
1159 | Is the installation team still coming today? | 2 | Pre-installation
1160 | Who can get someone down today to move my fixed blinds? | 5 | Pre-installation
1161 | Is there any news or update? | 2 | Post-installation
1162 | Please share your last offer. | 2 | Pre-payment
1163 | You are sending me a quotation but they didnt even take the measurements or visit, what is the solution now? | 5 | Pre-payment
1164 | Is site visit on Monday possible? | 3 | Pre-installation
1165 | What is the procedure to reschedule? | 2 | Pre-installation
1166 | Do you do referral fees? | 2 | No tag
1167 | How soon are your deliveries? | 2 | Pre-payment
1168 | When would installation be? | 3 | Pre-installation
1169 | Can I reschedule to Monday? | 2 | Pre-installation
1170 | Do you have a discount for first orders? | 5 | Pre-payment
1171 | Is it possible to get more discount? | 5 | Pre-payment
1172 | Can we do next Monday morning? | 2 | Pre-installation
1173 | Will I get any discounts? | 3 | Pre-payment
1174 | What is the approximate price before you come? | 5 | Pre-payment
1175 | Who is doing the installation? | 4 | No tag
1176 | Is there a number I can call to speak to someone? | 2 | No tag
1177 | Can you confirm that payment will be automatically collected or if I need a payment link? | 3 | Pre-payment
1178 | What are your charges? | 5 | Pre-payment
1179 | Can I claim the 30% discount? | 3 | Pre-payment
1180 | Can we ensure the installation date and time are correct? | 3 | No tag
1181 | Is it possible to book a visit at 14:00 today? | 2 | Pre-installation
1182 | Will you instruct the team to let me know before arriving? | 6 | Pre-installation
1183 | Do you deliver tomorrow? | 2 | Pre-payment
1184 | Can I schedule a measurement visit? | 4 | Pre-payment
1185 | Do you have motorized roller blinds? | 2 | Pre-payment
1186 | Are your measurements taken free of charge? | 5 | Pre-payment
1187 | Can you come today to finish installation? | 2 | Pre-installation
1188 | Can someone who speaks Arabic call me? | 5 | No tag
1189 | Can someone call me now please? | 3 | Pre-payment
1190 | Will they be able to complete everything by that time? | 3 | Pre-installation
1191 | May I check if I have an appointment today or tomorrow? | 3 | Pre-payment
1192 | Who will come to meet me there today? | 2 | Pre-payment
1193 | Could you please make the appointment at 6pm? | 3 | Pre-payment
1194 | Is it possible for you to fit our blinds today please? | 3 | Pre-installation
1195 | How long does it usually take to prepare and install? | 3 | Pre-installation
1196 | Do you have acoustic curtain linings? | 1 | Pre-payment
1197 | What is your name? | 2 | No tag
1198 | Are you able to arrange a visit at 3:00-3:30? | 1 | Pre-payment
1199 | When is the best confirmed time? | 2 | Pre-payment
1200 | Can we do 11:30? | 2 | Pre-payment
1201 | Can we reschedule for another date? | 2 | Pre-installation
1202 | Is express delivery available? | 2 | Pre-installation
1203 | Do you offer custom fabrics? | 2 | Pre-payment
1204 | Is there an extra charge for moving furniture during installation? | 3 | Pre-installation
1205 | What type of fabric is standard vs. premium? | 2 | No tag
1206 | Can I get a call back to discuss the quotation? | 4 | Pre-payment
1207 | Is there a discount for buying multiple windows? | 4 | Pre-payment
1208 | Are tie-backs available as an option? | 4 | Pre-payment
1209 | Do you include a remote control with the motorized blinds? | 2 | No tag
1210 | Is there a slot available after 5 pm? | 5 | Pre-installation
1211 | Can I order the system myself and have your team install it? | 3 | Pre-payment
1212 | Is it possible to see fabric samples or a catalog? | 5 | Pre-payment
1213 | Can we use the current fabric to extend them instead of a new set? | 5 | Pre-payment
1214 | I want to change the living room curtains to hang from the ceiling. | 3 | Pre-payment
1215 | Is it possible to make changes today? | 2 | Pre-installation
1216 | Can I call the team? | 4 | Pre-payment
1217 | Do you have physical locations to visit for samples? | 2 | Pre-payment
1218 | Is it possible to get a quotation online? | 2 | Pre-payment
1219 | Can I pay half now and the rest after delivery? | 3 | Pre-payment
1220 | When will the curtains be delivered and installed after payment today? | 3 | Pre-installation
1221 | The curtain in the office is not working; can you fix it? | 4 | Post-installation
1222 | Do you offer blackout lining or just blackout fabric? | 5 | Pre-payment
1223 | I need someone to install old curtains in my new apartment. | 2 | Pre-installation
1224 | Do you do wallpapers? | 3 | Pre-payment
1225 | Do you install curtains in already fitted windows? | 3 | Pre-payment
1226 | Can I get a refund and removal of the sheer? | 4 | Post-installation
1227 | Some curtains were scratched by my cat; do alterations fall under repairs? | 4 | Post-installation
1228 | Can you provide an approximate cost for the installation/fabric? | 5 | Pre-payment
1229 | Do you have blackout fabric options (preferably 3-pass)? | 2 | Pre-payment
1230 | What types of fabric do you have? Patterns? | 5 | Pre-payment
1231 | Can you send an updated quote? | 3 | Pre-payment
1232 | Do you provide removal of existing curtains (dismantling)? | 3 | Pre-installation
1233 | When can the team come for installation/visit? | 5 | Pre-installation
1234 | Do you offer discounts? How much discount can I get? | 3 | Pre-payment
1235 | How many years warranty do you offer on tracks/fabric/motor? | 3 | Post-installation
1236 | Do you provide insurance to cover any damage during installation? | 1 | Post-installation
1237 | Is there a way to pay in installments? | 3 | Pre-payment
1238 | What is your office address/location? | 3 | Pre-payment
1239 | Can we aim for a specific day (e.g., Friday/Monday/Wednesday)? | 3 | Pre-installation
1240 | Do you have wallpapers collection? | 1 | Pre-payment
1241 | Is the fabric available to order now? | 2 | Pre-payment
1242 | Will you provide the trade licence and contractor documents? | 6 | Pre-payment
1243 | Do you offer a payment plan (e.g., 50% upfront and 50% on completion)? | 4 | Pre-payment
1244 | What is your warranty for the rail system? | 3 | Post-installation
1245 | Can I schedule a visit for a specific day/time? | 5 | Pre-installation
1246 | Are blackout curtains guaranteed to block all light? | 2 | Pre-payment
1247 | Is there a home visit option? | 4 | Pre-payment
1248 | Can you book an appointment for tomorrow? | 2 | Pre-installation
1249 | Will the team come today as scheduled? | 4 | Pre-installation
1250 | Do you offer custom-made sizes? | 3 | Pre-installation
1251 | What is the difference between your blind/curtain styles? | 1 | Pre-payment
1252 | Are there any charges if I cancel or don't proceed with the installation? | 2 | Post-installation
1253 | Do you have a website? | 5 | Pre-payment
1254 | Can I book a home visit? | 3 | Pre-installation
1255 | Are fabric samples available? Are there blackout options? | 3 | Pre-payment
1256 | Will someone from your team bring fabric samples to the office/home visit? | 5 | Pre-payment
1257 | Can you show me fabric/catalog options again? | 2 | Pre-payment
1258 | What is the lead time for manufacturing and installation after ordering/selection? | 3 | Pre-installation
1259 | Is it possible to provide my own fabric and get a separate quotation for labor/installation only? Can you give me two quotes: one with your fabric and one with my fabric? | 3 | Pre-payment
1260 | Is the appointment/visit confirmed? | 9 | Pre-installation
1261 | When will your team arrive? Can you check the scheduled arrival time for me? | 2 | Pre-installation
1262 | What is the price/quote/cost estimate? | 3 | Pre-payment
1263 | Can you provide an estimate without a viewing? | 4 | Pre-payment
1264 | What is the discount/promo code? Can you reduce the price/discount to [amount] or give the best possible discount? | 3 | Pre-installation
1265 | Do you offer repairs for torn curtains or broken mechanisms (clicking sounds, sliding holders)? | 2 | No tag
1266 | Is my order cancelled? Can I cancel my order? | 6 | Pre-installation
1267 | What is the explanation for the price difference/discrepancy between your quote and others/online prices? | 6 | Pre-payment
1268 | Can you arrange access with the building management (e.g., Emaar)? | 3 | Pre-installation
1269 | What is the difference between American and Wave styles? Is one better than two separate curtains? | 4 | Pre-payment
1270 | How many days does it take after selecting to finish/install? | 5 | Pre-installation
1271 | Can we schedule delivery for a specific date (e.g., October 12)? | 2 | Pre-installation
1272 | Why can't the curtains be made and brought immediately? Why is there such a lead time? | 3 | Pre-installation
1273 | What material are roller blinds made of? | 1 | Pre-payment
1274 | Can you fix/install casettes for my two blinds? | 2 | Pre-installation
1275 | Can you provide a copy of your trade license? | 3 | Pre-installation
1276 | Does the price include a smart motor/system (Tuya, Somfy, etc.)? Is a hub needed? Can curtains open/close automatically from an app? | 2 | Pre-payment
1277 | Can we cancel this order? | 3 | Pre-installation
1278 | Why was my appointment cancelled? | 2 | Post-installation
1279 | Did they finish the work? | 3 | Post-installation
1280 | When will you deliver? | 4 | Pre-installation
1281 | Do you visit Sharjah? | 3 | Pre-payment
1282 | Will you remove the existing curtains? | 5 | Post-installation
1283 | How can I find your contact details? | 2 | Pre-payment
1284 | Why did you cancel my appointment so quickly? | 4 | Pre-installation
1285 | When will the corrected blinds be ready? | 4 | Post-installation
1286 | Can we see the fabric sample before installation? | 3 | Pre-payment
1287 | Will you be coming today? | 4 | Post-installation
1288 | What are your services? | 5 | Pre-payment
1289 | Can your expert visit tomorrow? | 5 | Pre-installation
1290 | We want to schedule for a site visit. | 2 | Pre-payment
1291 | Can we move the installation to Friday? | 4 | Pre-installation
1292 | Can you show me the styles? | 2 | Pre-payment
1293 | Can I call you? | 6 | Pre-payment
1294 | Is there any chance I can bring forward the installation of the curtains? | 1 | Pre-installation
1295 | Can someone come to install? | 4 | Pre-installation
1296 | Is there a warranty on the curtain rails? | 2 | Post-installation
1297 | What is the cleaning procedure for the curtains? Can they be machine washed? | 4 | Post-installation
1298 | Who is meeting me? | 4 | No tag
1299 | What happens next after paying without booking a date? | 2 | Pre-installation
1300 | Do not send a random person. | 3 | Pre-payment
1301 | Give me a quote for both. | 1 | Pre-payment
1302 | Can you arrange a visit to our current address first, as we are in the process of signing the contract? | 4 | Pre-payment
1303 | How do I move forward if you are not returning calls or answering messages? | 6 | Pre-installation
1304 | What further assistance do you need since I have already booked a visit? | 3 | Post-installation
1305 | What will be the price? | 4 | Pre-payment
1306 | Would you prefer to come and check first? | 3 | Pre-payment
1307 | Does your price include installation fees and other charges? | 4 | Pre-payment
1308 | Is it okay if I change the fabric for the rest of the rooms? | 2 | Pre-payment
1309 | Can I get an estimate for sheer curtains and curtains in the same option? | 2 | Pre-payment
1310 | Do you have a curtain re-mounting service for customers moving to a new apartment? | 4 | Pre-installation
1311 | Will an installation on the ceiling work? | 3 | Pre-payment
1312 | Can you arrange a visit as soon as possible? | 3 | Pre-installation
1313 | What is the purpose of sending me this message? | 7 | Pre-payment
1314 | Can I get a discount or promo code before completing payment for my large order? | 5 | Pre-payment
1315 | Can you let me know the earliest possible date for installation of my curtains? | 1 | Pre-installation
1316 | Can you issue a refund since I no longer want the order? | 2 | Post-installation
1317 | Did you fix the issue with the curtain length? | 3 | Post-installation
1318 | What kind of work is your team doing? | 4 | No tag
1319 | Can I make an appointment for someone to come take measurements? | 5 | Pre-payment
1320 | Can you help me add the 3 bedrooms to my quote? | 2 | Pre-payment
1321 | Can you help me with this issue? | 3 | Pre-payment
1322 | Why have you not checked this before since we discussed it on the phone on Saturday? | 2 | Pre-installation
1323 | Do you have velvety type blackout curtains available? | 2 | Pre-payment
1324 | Is a 30-minute slot the whole appointment time? | 5 | Pre-payment
1325 | Can I change my curtain to an automatic one? | 5 | Pre-payment
1326 | Is this price double of the other two quotes I received? | 4 | Pre-payment
1327 | When will you be available to come? | 5 | Pre-payment
1328 | Can you help me with roller blinds and curtain track for a large window door with measurements of 136 inches length and 112 inches height? | 5 | Pre-payment
1329 | When can I book a curtains appointment? | 4 | Pre-payment
1330 | Did I understand correctly that reinstallation is this Friday? | 1 | Pre-installation
1331 | I have a damaged curtain. Can you help? | 3 | Pre-installation
1332 | Will this be put up as scheduled ASAP? | 3 | Pre-installation
1333 | Do you have colours other than beige and white curtains? | 2 | Pre-payment
1334 | Do you offer this kind of service to move them and reinstall? Also any curtain cleaning services? | 3 | No tag
1335 | If no slot available for installation on Monday or Tuesday, would Wednesday be okay? | 2 | Pre-installation
1336 | Sure, when can they come? | 3 | Pre-installation
1337 | Hi, when will my refund for the curtains be issued? | 4 | Post-installation
1338 | Why wasn't I informed before payment that the option I chose is the more expensive one? | 3 | Pre-payment
1339 | Can you send your prices? | 3 | Pre-payment
1340 | Do you have anyone else who can come tonight? | 1 | Pre-installation
1341 | Can you bring fabric also? | 2 | Pre-payment
1342 | Do you provide the service of resizing, cutting and installing the blinds? | 5 | Post-installation
1343 | Since Thursday I'm trying to schedule a visit to check sizes and give a quotation. | 2 | Pre-payment
1344 | Can we book it for the 30th? | 5 | Pre-installation
1345 | Hello, I am waiting for someone to share a quote for curtains. | 3 | Pre-payment
1346 | How much do you charge for removing and installation if no resizing is needed? | 3 | Post-installation
1347 | Ok - when can someone come? | 4 | Pre-installation
1348 | Hi I am looking for one sheer curtain. | 7 | Pre-payment
1349 | May I know if someone will contact me before arrival? | 5 | Pre-installation
1350 | if i want to do a new one how much it costs? | 3 | Pre-installation
1351 | Can you send me some available slots or an email with some suggestions? | 3 | Pre-installation
1352 | Is it free? | 3 | Pre-payment
1353 | As per your FB ad, you advise around AED 800 I will get the deal including free visit & installation. Is this still valid? | 2 | Pre-installation
1354 | And for the RW living room, I want to also remove the sheer curtain and keep only the blackout curtain. | 2 | Pre-installation
1355 | Can I please change address it's just next by building | 1 | Pre-installation
1356 | Are your electric curtains only with remote no app based ones or ones to link to Alexa? | 1 | Pre-payment
1357 | When will I receive my refund? | 3 | Post-installation
1358 | Can you bring all of your light pink fabrics? | 2 | Pre-payment
1359 | Are there different timings available like evening for installation? | 5 | Pre-installation
1360 | Will it take long to prepare after sending pictures? | 4 | Pre-installation
1361 | Are there other availability slots besides Monday? | 4 | Pre-installation
1362 | How much is the alteration visit? | 3 | Pre-payment
1363 | Can we do Tuesday for installation (11am onwards)? | 2 | Pre-installation
1364 | Do you have blackout curtains that have tiny holes? | 2 | Pre-payment
1365 | How long do I have to wait for installation after visit? | 2 | Pre-installation
1366 | Can you book an installation visit for me this Saturday? | 4 | Pre-payment
1367 | Please send me a confirmation for Tuesday 2pm install. | 1 | Pre-installation
1368 | Can you tell me what time is available for tomorrow? | 3 | Pre-installation
1369 | Hello, can someone get back to me please? | 5 | Pre-installation
1370 | Can you give me a better offer? | 4 | Pre-payment
1371 | Please follow up on install date. | 3 | Pre-installation
1372 | Which rooms needs to be done? | 2 | Pre-installation
1373 | How much time does it take to make curtains with installation? | 2 | Pre-installation
1374 | Do we have an update on the time of installing and documents? | 5 | Post-installation
1375 | Till when can this be resolved? | 3 | Post-installation
1376 | We need motorised curtain rails. | 3 | Pre-installation
1377 | How late will the team be here? | 6 | Pre-installation
1378 | So cancel order of curtains And kindly install the ones I've already purchased. Only achievable if you kindly send me requested documents and give me a date | 2 | Pre-installation
1379 | What time would he be able to come over? | 4 | Pre-installation
1380 | Hi, do you have curtains that are thick enough to help soundproof our living room? Requesting for a visit. | 3 | Pre-payment
1381 | I expected 30% discount. | 4 | Pre-payment
1382 | This would be great. We have many windows . When would be good to come ? | 4 | Pre-payment
1383 | I need the your price before please. | 2 | Pre-payment
1384 | Would you happen to be available for today? | 3 | Pre-installation
1385 | Pls advise the price range for blackout curtains. | 3 | Pre-payment
1386 | Your offer is extremely expensive. I find the same for half of your price. | 3 | Pre-payment
1387 | Hi! I have received your number from a friend. I'm interested in receiving a quote for bespoke curtains. Please let me know how to move forward from here? Thank you so much! | 3 | Pre-payment
1388 | Hi, I did the 50% payment. | 2 | Pre-installation
1389 | Well I don't have much time for the curtains to be installed and you failed to deliver. I am traveling this week | 3 | Pre-installation
1390 | I got a quote but your colleague who came to do the measurements said he would try and provide the 30% discount. | 3 | Pre-payment
1391 | Hello i need to get the quote guys. Please remove kids room. And i can pay and we can proceed | 4 | Pre-payment
1392 | What's better to protect from sun, blackout blinds or blackout curtains | 5 | No tag
1393 | Hello. I'm looking for a help. I have my own curtains but need to buy and install curtain rails. 4 windows. I need double rails for each window. With Curtains clips. Window length is approximately: 210cm 350cm 295cm 225cm Each window has a | 2 | No tag
1394 | Can u come to ajman | 3 | Pre-payment
1395 | Can you come today at 1:30 pm or not | 2 | Pre-installation
1396 | Is it okay to add material? | 5 | Pre-installation
1397 | Will the fabric be black out? | 2 | Pre-payment
1398 | Is there a showroom to see fabrics? | 3 | Pre-payment
1399 | What is your price range for quotes? | 5 | Pre-payment
1400 | How much would it cost to add a second layer or make two-way sheers? | 1 | Pre-installation
1401 | Can you confirm the fabric color/material chosen previously? | 2 | Pre-installation
1402 | Will someone speak Arabic? | 2 | Pre-payment
1403 | When will my order be delivered/installed? | 3 | Pre-installation
1404 | Can we book a visit for tomorrow? | 3 | Pre-installation
1405 | Can I get an estimate/quote? | 4 | Pre-payment
1406 | Can we plan a visit later today/earlier? | 3 | Pre-installation
1407 | Do you take projects in [address/city]? | 3 | Pre-installation
1408 | Will they still come if the visit was supposed to be today? | 3 | Pre-installation
1409 | Can you send me examples of your work? | 3 | Pre-installation
1410 | Who should I call? | 5 | Pre-installation
1411 | Are the curtains made for wavy style? | 3 | Pre-payment
1412 | Is this the final price? | 2 | Pre-payment
1413 | Can you help repair my drawstring? | 4 | Post-installation
1414 | Can I see an updated price that is lower than the previous one? | 3 | Pre-payment
1415 | When will you call me? | 5 | Pre-installation
1416 | I want to confirm that the fabric reselection will have to be for both windows, not just 1. | 3 | Pre-installation
1417 | When is the installation possible? | 3 | Pre-installation
1418 | How can I choose curtains if only a 1-hour time slot is booked? | 3 | Pre-installation
1419 | Can you bring the samples tomorrow so I can decide? | 2 | Pre-payment
1420 | What kind of basic unprofessional communication is this if you can't install today after asking for an available slot? | 4 | No tag
1421 | Can we meet in the middle at 11:30-12 for installation? | 2 | Pre-installation
1422 | Can the curtains be made a little longer to touch the floor? | 2 | Pre-installation
1423 | Are the installers still coming? | 5 | Pre-installation
1424 | Is it possible to get the curtains installed a day after the quotation? | 1 | Pre-installation
1425 | Is there any chance the installation can be done on Oct 8th at 5:30? | 6 | Pre-installation
1426 | Can I have an update on when my shades can be installed? | 1 | Pre-installation
1427 | I need both the curtain back on the track. | 1 | Pre-installation
1428 | I'm looking for a battery-powered motorized curtain system. Which systems do you offer, including exact motor models, total price, and availability of Zigbee or Matter support without a proprietary bridge? | 5 | Pre-payment
1429 | Can I see any model? | 3 | Pre-payment
1430 | Do you have the size? | 1 | Pre-payment
1431 | When can I expect the curtains to be here? | 2 | Pre-installation
1432 | Is it possible to install bedroom curtains this week after payment? | 3 | Pre-installation
1433 | Do you do shortening for existing curtains? | 2 | Pre-installation
1434 | Do the technicians visit with samples? | 3 | Pre-payment
1435 | Would it be possible to book an appointment with a technician to discuss requirements and get a quotation since I don't have a UAE phone number yet? | 4 | Pre-payment
1436 | Also the overlap issue needs to be resolved. | 2 | No tag
1437 | Do you offer fire resistant curtains? | 2 | Pre-payment
1438 | How can I receive the update or information I requested? | 3 | Pre-payment
1439 | Hello. Somebody recommended your services. I would be interested in blackout curtains for a bedroom. Can we discuss that? | 4 | Pre-payment
1440 | Do you offer services in Dubai? How can I arrange a consultation and get a quotation for an architect working on an apartment? | 3 | Pre-payment
1441 | Hi pls confirm updated price. | 3 | Pre-payment
1442 | Does the price include eyelet style or is it something else? | 2 | No tag
1443 | Why aren't you answering? | 5 | Pre-payment
1444 | Can you give me both estimates and photos? | 4 | Pre-payment
1445 | Do U just put the pelmet box? | 1 | Pre-installation
1446 | Can you share a photo of your work? | 2 | Pre-payment
1447 | I don't need the curtain...just need the pelmet box. | 4 | Pre-installation
1448 | What if we added electronic curtain buttons on the wall? | 3 | Pre-installation
1449 | Are the prices mentioned for 100% linen blackout fabric? | 4 | Pre-payment
1450 | Good afternoon Please advise your contractor to visit Al Nada 1 block A security office to obtain work permit before starting the work. | 3 | Pre-installation
1451 | Do they work on Saturday? | 1 | No tag
1452 | Since I also need curtains in the living room, the least you could do is offering me a very competitive price for both. | 3 | Pre-payment
1453 | Do you have a warranty? | 3 | Post-installation
1454 | Hi did the team confirm? | 4 | Pre-payment
1455 | I am shifting to new apt want to check price for installation of cutains | 4 | Pre-payment
1456 | Please reschedule the meeting to October 4. | 4 | Pre-installation
1457 | Can you whatsapp me to arrange a meeting? | 4 | Pre-payment
1458 | So can he visit again? | 2 | Pre-payment
1459 | Can you double check? | 2 | No tag
1460 | I am still waiting for a confirmation for tomorrow? | 2 | Pre-installation
1461 | Ok is this for both rooms? | 6 | Pre-installation
1462 | pls setup meeting to discussion our curtain requirement. | 5 | Pre-payment
1463 | Any updates on the quote? | 2 | Pre-payment
1464 | Hello, i saw there is a 30% deal on. What is the promo code to make booking? | 3 | Pre-payment
1465 | Great Will waiting for your answer about price | 5 | Pre-payment
1466 | Hi, my replacement curtains arrived but I'm not happy with them. They are badly creased and have a small section has a hole in the fabric. | 2 | Post-installation
1467 | Do you do installations if I have the curtains? | 2 | Pre-payment
1468 | Would be nice if you can give a rough pricing pls | 2 | Pre-payment
1469 | Also we had 30% discount available on the remaining curtains. | 2 | Post-installation
1470 | Is that for the blinds and the new curtains? | 1 | Post-installation
1471 | Could you guys bring and set up please | 3 | Pre-installation
1472 | Hi are they coming with other fabric or the same ones? | 2 | Pre-payment
1473 | Please arrange for tomorrow home visit | 3 | Pre-installation
1474 | Hi, i want to get a quote for installing ripple wave curtains and sheer curtains. My room is 363cm wide. | 1 | Pre-payment
1475 | Can you pls share how does both look like? | 4 | Pre-payment
1476 | This has been very stressful . come take whatever that was installed and I want a full refund | 1 | Post-installation
1477 | If thats withing my expected pricing range then you can visit. Or else, lets save both our time | 2 | Pre-payment
1478 | Hello, are you able to send me an invoice or details on the curtains I ordered please? | 1 | No tag
1479 | Was there any update here? | 3 | No tag
1480 | Hi I was hoping you can help me. I purchased some curtains from you and have done some renovations so need some help to refit the curtains? Thank you | 5 | Post-installation
1481 | Can you visit the apartment to quote? | 2 | Pre-payment
1482 | Can you visit/meet to provide a quote and take measurements? | 7 | Pre-payment
1483 | Are black out curtains available? | 3 | Pre-payment
1484 | Can we install on Saturday? | 3 | Pre-installation
1485 | Do you deliver/install in Sharjah emirate? | 2 | Pre-payment
1486 | Will someone be available to call me instead of automated messages? | 9 | Pre-payment
1487 | Can you provide swatches/fabric samples? | 3 | Pre-payment
1488 | Do you have cat-safe sheer curtains? | 3 | Pre-payment
1489 | Do you visit Abu Dhabi? | 3 | Pre-payment
1490 | Is this a mistake? | 4 | Post-installation
1491 | Can I please book an appointment for someone to come in for consultation? Maybe Friday morning if possible. | 3 | Pre-payment
1492 | Can you please offer that price? | 2 | Pre-payment
1493 | What fabric you are using ? | 3 | Pre-payment
1494 | Is the roller curtain automatic? / Like does it have automatic feature | 3 | Pre-payment
1495 | How long do they need to come / How long it takes you to deliver The curtains | 2 | Pre-installation
1496 | When is my appointment? / When are u installing my curtains today? | 4 | Pre-installation
1497 | Can you please give me a call / Can I please know the starting prices for curtains? / Can i please understand why i wasnt getting any answers on my other number | 1 | Pre-payment
1498 | Is it possible to be earlier / Is there anyway we can get further discount? / To secure your preferred date and time | 5 | Pre-installation
1499 | Would the stapling be visible? | 1 | Pre-installation
1500 | When will they arrive? / Hello, can I get an update on when the curtains will get delivered? | 2 | Pre-installation
1501 | Is 30 minutes enough for them to install 2 curtains? / Is it possible to be earlier | 4 | Pre-installation
1502 | Can you do Thursday 8th instead? / Hello, I keep receiving messages that your team will come to my house for a visit | 2 | Pre-installation
1503 | What type of motors do you offer?? how about connectivity is it Wi-Fi/Bluetooth? what apps to utilize it? | 3 | Pre-payment
1504 | Can you send me the fabric samples/catalog? | 3 | Pre-payment
1505 | What is the cost/quote for installation and materials? | 8 | Pre-payment
1506 | Can I cancel my appointment/order? | 2 | Pre-installation
1507 | Will you bring/install new motors/curtains/fabric? | 4 | Pre-installation
1508 | Do you offer blackout/sheer/customized fabric options? | 4 | Pre-payment
1509 | Will you bring ID/catalog/samples for my visit? | 3 | Pre-payment
1510 | Can you provide an invoice/breakdown of costs? | 5 | Pre-payment
1511 | Will you fix/install the motor/wires properly? | 3 | Post-installation
1512 | Do you operate in Sharjah/Abu Dhabi? | 3 | Pre-installation
1513 | Can you send someone for measurements? | 5 | Pre-installation
1514 | Do you provide quotes? | 7 | Pre-payment
1515 | Do you take down existing curtains for removal or replacement? | 3 | Pre-installation
1516 | Do you offer custom blackout roller blinds with a cassette? | 2 | Pre-payment
1517 | What is the warranty policy on blind material/fitting issues? | 4 | Post-installation
1518 | Can they come on Friday? | 3 | Pre-installation
1519 | Can you confirm that the installation appointment is for Friday at 10 am? | 2 | Pre-installation
1520 | When will our curtains come? | 3 | Pre-installation
1521 | Is there any way we could do it tomorrow? | 5 | Pre-installation
1522 | What can I do for the curtains I have? | 3 | Pre-installation
1523 | Can I postpone the installation date? | 2 | Pre-installation
1524 | Will you install roller blinds? | 3 | Pre-installation
1525 | Will anyone be available to reply? | 3 | No tag
1526 | Are you coming for the scheduled time? | 3 | Pre-installation
1527 | Do you do curtain cleaning, repairs, and reinstallation? | 4 | Post-installation
1528 | Can we place our order on hold? | 7 | Pre-installation
1529 | Is there an option to schedule work on a Saturday? | 2 | Pre-installation
1530 | Will the fabric for the order be ready? | 5 | Pre-installation
1531 | Is there a free home visit or measurement consultation? | 7 | Pre-payment
1532 | Can you arrange a site visit and bring fabric samples? | 4 | Pre-payment
1533 | How much does a quote cost or is it free? | 4 | Pre-payment
1534 | What fabric colors and styles do you have? | 3 | Pre-payment
1535 | Can you customize the curtain style (e.g., wave/S-fold, weighted hem)? | 3 | Pre-payment
1536 | Do you have different prices for standard vs. blackout fabrics? | 2 | Pre-payment
1537 | Is there an inspection charge or is it free? | 2 | Pre-payment
1538 | What happens if the quote price changes after measurement? | 3 | Pre-payment
1539 | Can you deliver/install on a specific date (e.g., same day, next week)? | 3 | Pre-installation
1540 | Do you need to be pre-authorized before charging a deposit? | 2 | Pre-installation
1541 | How do I get my invoice with warranty details? | 2 | Post-installation
1542 | Can you call me to discuss options? | 3 | Pre-payment
1543 | Do you have wallpaper or just curtains? | 2 | Pre-payment
1544 | Are you working on Saturday and Sundays? | 4 | Pre-installation
1545 | I am trying to pay by card, but the payment is being declined. | 2 | Pre-payment
1546 | Can you arrange installation starting from the 30th of September at 4 PM? | 4 | Pre-installation
1547 | Will you deliver the curtain holder with the installed curtains as promised last job? | 4 | Pre-installation
1548 | Why did you cancel my scheduled sales visit last week without calling me? | 4 | Pre-installation
1549 | Will you refund the 10% from my order today? | 2 | Pre-installation
1550 | Is the quoted price correct for two curtains only? | 4 | Pre-payment
1551 | Can you confirm the appointment today at 5:30 PM? | 3 | Pre-installation
1552 | Why do we need to confirm the appointment time a second time when we already agreed on 9am during yesterday's visit? | 4 | Pre-installation
1553 | Can I bring the fabric options as well on the 10th, we maybe need one more curtain for the lounge. | 6 | Pre-payment
1554 | Are there broken blinds or installation issues? | 4 | Post-installation
1555 | When I chose the fabric from the swatch book it was too small to see how dark or thick it will be. I wanted something less dense. | 3 | Pre-payment
1556 | Is this the only request? I believe my wife had also concerns regarding light coming through in the other room? | 1 | Post-installation
1557 | Last time my order was around AED 6000 and they applied 30% discount. Can you match this or explain the price difference? | 3 | Pre-payment
1558 | Can you collect on Monday? | 2 | Pre-installation
1559 | Please send the invoice and payment link when they are done. | 6 | Pre-installation
1560 | How long will it take to send the quote and make the curtains? | 4 | Pre-installation
1561 | Can they come today at 12pm? | 1 | Pre-installation
1562 | Please make the refund as soon as possible because they weren't at the scheduled time. | 3 | Post-installation
1563 | Is there a charge for altering existing curtains (shortening width or length)? | 3 | Post-installation
1564 | Is 7300 AED the best price? | 4 | Pre-payment
1565 | The hardware is very cheap, and construction of the Roman blind/stitching etc is poor. | 1 | Post-installation
1566 | Hello, I didn't get the offer yet. | 3 | No tag
1567 | Can you please send me how many drapewell we bought? | 2 | No tag
1568 | Hi I'm looking for Roman blinds for my patio doors, do you have patterned fabric, that can also be used for matching curtains? | 3 | Pre-payment
1569 | What about rail? Will you install rail also? | 4 | No tag
1570 | Could we reschedule the curtain hanging one last time—to October 1st? | 4 | Pre-installation
1571 | Do you do repairs of the hangers and the rail? | 4 | Post-installation
1572 | Will u let me know exactly what time ahead of time | 3 | Pre-installation
1573 | Can we have a quote for the given dimensions? | 4 | Pre-payment
1574 | The mobile number is [phone], do u have any availability tomorrow or this week between 9am & 5pm? | 3 | Pre-installation
1575 | Thank you. Payment settled | 3 | Pre-installation
1576 | Is this the price for manual option, right? What about motorised? | 2 | Pre-payment
1577 | Do you supply rails, hooks, or trackers separately? | 3 | Pre-installation
1578 | Can you confirm if the team will visit on [date]? | 5 | Pre-installation
1579 | When will the invoice be resolved? | 3 | Post-installation
1580 | What is the estimated arrival time (ETA) of the installation team? | 1 | Pre-installation
1581 | Do you supply curtain poles? | 2 | Pre-installation
1582 | Do you do cassette rollers in track? | 1 | Pre-payment
1583 | What is the price range for electronic curtains? | 4 | Pre-payment
1584 | Do you have a price range list? | 3 | Pre-payment
1585 | Did you just charged my card directly? | 2 | Pre-installation
1586 | Do your team members pretend to come and fix during weekends? | 1 | Pre-installation
1587 | Can you change the delivery time to Friday? | 2 | Pre-installation
1588 | Is it possible to fix the curtain rolling issue where it slides towards the middle? | 4 | Post-installation
1589 | Will the track be on the ceiling for this case? | 2 | Post-installation
1590 | Can they come between 2 and 3 for installation? | 2 | Pre-installation
1591 | How much is the price per meter? | 6 | Pre-payment
1592 | Is Sunday available for a visit? | 2 | Pre-installation
1593 | Are you able to provide a quotation today? | 6 | Pre-payment
1594 | Can you provide a price list? | 5 | Pre-payment
1595 | Do you have green options for the roman cascade blinds? | 2 | Pre-payment
1596 | Could you give me the approximate cost for manual and motorised blinds? | 2 | Pre-payment
1597 | Brought wrong rails and curtain size; do you have these issues? | 3 | Post-installation
1598 | Do you provide dismantling and installation services for another apartment? | 4 | Pre-installation
1599 | Do you have SPC or smart motorised systems available? | 1 | Pre-payment
1600 | Can you recommend the best sheer/voile fabric that isn't too thin? | 3 | Pre-payment
1601 | I'm looking for a simple light/silver-grey curtain. Could you recommend your most affordable option, including the track and installation? | 4 | Pre-payment
1602 | Do you have Velcro or magnet solutions to keep curtains closed? | 1 | Pre-payment
1603 | Do you perform installation on Sunday? | 2 | Pre-installation
1604 | How much is the down payment and final balance? Is there a specific payment link/structure? | 6 | Pre-installation
1605 | Do you have a three-layer blackout curtain made entirely of fabric without vinyl/plastic backing? | 2 | Pre-payment
1606 | I would like to get a preliminary quote for a window of 190x255, cassette blackout roller with side channels. | 4 | Pre-payment
1607 | What is the cost for the pelmet box? | 2 | Pre-payment
1608 | Your team visited and said the skirting of the curtain is not 10cm. | 2 | Post-installation
1609 | About what I should to speak with him? If he even doesn't know my question | 5 | Pre-payment
1610 | Ok great so tomorrow at 9 they will come? | 2 | Post-installation
1611 | Can you try to make it on 2nd? | 2 | Pre-installation
1612 | Can I please know the starting prices for curtains? | 1 | Pre-payment
1613 | What materials/colors are included in the standard quote? | 3 | Pre-payment
1614 | Can you explain the special instructions paragraph? | 5 | Pre-installation
1615 | When will you deliver and install the correct blackout curtains? | 2 | Pre-installation
1616 | What is your price per square meter? | 4 | Pre-payment
1617 | Are your prices for villas different from apartments? | 4 | Pre-payment
1618 | How easy is it to replace the wheels/gliders? | 4 | Post-installation
1619 | Will the fabric be pre-shrunk before being made? | 3 | Post-installation
1620 | Can we go ahead with ordering for this bedroom that was measured previously but not purchased? | 3 | Pre-installation
1621 | Can you come to check my existing curtains and see if you can install them or not? | 3 | Pre-installation
1622 | Is someone available to come at 1:30 today? | 3 | Pre-installation
1623 | Why has a person from your team not contacted me regarding the scheduled arrival? | 2 | Post-installation
1624 | If the person is unable to arrive on time, can I file a complaint and request a refund? | 2 | Pre-installation
1625 | Which certification confirms that curtain yarns are flame-resistant in Dubai? | 1 | Pre-payment
1626 | What is the latest time you can offer? | 3 | Pre-installation
1627 | Do you come after 5 pm? | 2 | Pre-installation
1628 | Is the price for one or two windows? | 4 | Pre-payment
1629 | What is the cost of repairing the blinds? | 5 | Post-installation
1630 | Are there pet-friendly curtain options? | 7 | Pre-payment
1631 | Can you send an invoice itemised into two separate sections: 1. Curtain rods and installation, 2. Curtains? | 2 | No tag
1632 | Where is the new quotation/quote? | 2 | Pre-payment
1633 | Why did you change the booking time without asking me? | 5 | Pre-installation
1634 | What is the cost for removing blinds and tracks from one location and installing them in another? | 3 | Post-installation
1635 | Can you send invoices for these amounts? | 3 | Pre-installation
1636 | Are you still coming at 10:30? | 6 | Pre-installation
1637 | What is the difference between premium and basic plans/products? | 2 | Pre-installation
1638 | How can you charge me a quotation for something I didn't order? | 2 | Pre-payment
1639 | Is the time slot 1:30pm or 2pm? | 6 | Pre-installation
1640 | Which team handles curtain alteration requests for existing Drapewell, and how is this logged in the system? | 3 | No tag
1641 | What is my address for delivery/visit? | 2 | Pre-payment
1642 | Good quality Roman blinds are supposed to have a plain lining in the back. Do you comply with this? | 5 | Pre-payment
1643 | Do you still have the discount on website (30% off)? | 3 | Pre-payment
1644 | For now I need a different fabric for the living room because I believe you didn't make it yet. | 2 | Pre-installation
1645 | Is there nothing earlier than 10:30am? | 4 | Post-installation
1646 | Will they still be ready for Saturday after selecting today? | 6 | Pre-installation
1647 | Will the team fix broken rails or handle electrical connections? | 4 | Post-installation
1648 | Do you have [blackout/sheer/light/linen/cotton/European flax] curtains? / Are these 100% natural fabric? | 1 | Pre-payment
1649 | Do you offer discounts (e.g., Black Friday)? | 2 | Pre-payment
1650 | Can you fix the issue here or within a day? | 3 | Post-installation
1651 | Do you ship outside Auh (e.g., DAMAC Lagoons, Al Hudaiba)? | 3 | Pre-payment
1652 | How many days after collection do you return added items (e.g., velcro)? | 1 | Post-installation
1653 | Is my bedroom curtain ready? | 1 | Pre-installation
1654 | Why are the curtains still not installed after a week? | 2 | Post-installation
1655 | What is the price range for adding blackout lining to existing curtains or as a separate layer? | 3 | Post-installation
1656 | Do you have windproof electric roller blinds for a balcony? | 1 | Pre-payment
1657 | What is the minimum cost of your job? | 1 | Pre-payment
1658 | Are the prices the same? | 6 | Pre-payment
1659 | Will the new curtains be added today? | 4 | Pre-installation
1660 | What is the difference between American and Wave blinds? | 1 | Pre-payment
1661 | Are there different sizes or lengths available for blinds like 180cm wide? | 2 | Pre-payment
1662 | Why was I charged double for items already included in the first quote? | 2 | No tag
1663 | Can you do it by Friday? | 3 | Pre-installation
1664 | Are there other available installation dates this week? | 4 | Pre-installation
1665 | What discount percentage is applied to orders between AED 4,000 and AED 4,999? | 8 | Pre-payment
1666 | How much does a Tusato motor cost approximately? | 4 | Pre-payment
1667 | What is the charge per curtain for alteration work when moving to a new location? | 3 | Post-installation
1668 | What is the fee for pick-up and drop-off service? | 3 | Post-installation
1669 | On which day are curtains generally installed after payment? | 5 | Pre-installation
1670 | Is installation scheduled on Sundays? | 2 | Pre-installation
1671 | How much does alteration service for curtains cost per item? | 4 | Pre-installation
1672 | What is the starting price for a motorized curtain system? | 2 | Pre-payment
1673 | Can customers control motorized curtains with voice commands? | 3 | Pre-installation
1674 | What happens if the scheduled technician cannot arrive due to an emergency? | 4 | Post-installation
1675 | Does the company have a physical store location? | 2 | Pre-payment
1676 | How many working days does it take to install curtains after payment confirmation? | 3 | Pre-installation
1677 | Is there a fee for changing the design or dimensions of an order after production has started? | 2 | Pre-installation
1678 | How long does a customer have to review their order summary before changes are considered final? | 3 | Pre-installation
1679 | Can the team perform fabric selection visits for existing customers? | 4 | Pre-payment
1680 | What bank details are provided for payment via bank transfer? | 1 | Pre-installation
1681 | Are there specific visiting hours on Sundays? | 3 | Pre-installation
1682 | Can I reschedule the visit? (e.g., to Saturday afternoon or another day) | 4 | Pre-installation
1683 | Can I get a quote for curtains? / Approx prices can you tell me please? | 3 | Pre-payment
1684 | Do you have black out curtains / Do you sale these? | 2 | Pre-payment
1685 | Can I see the material/catalogue to choose fabric/colors before ordering? | 3 | Pre-payment
1686 | How much do you charge for motorization/installation/total? | 3 | Pre-payment
1687 | Do you provide/install in Abu Dhabi? | 4 | Pre-installation
1688 | Are there building noisy work timings I should be mindful of? | 2 | Pre-installation
1689 | Will drilling noise be very loud? | 4 | Pre-payment
1690 | Can you remove and reinstall curtains/move them to a new apartment? | 5 | Pre-installation
1691 | Do you offer discounts/reduce the quote? | 2 | Pre-payment
1692 | Is this quotation final and non-negotiable? | 3 | Pre-payment
1693 | Can you provide a price reduction for a small number of curtains (fewer than full hour)? | 3 | Pre-payment
1694 | Do you have fabric types like linen available? | 1 | Pre-payment
1695 | Does blackout let a bit of light in / Is it necessary that blackout blinds are totally opaque? | 4 | Pre-payment
1696 | How long are the curtains? / How much length do I need? | 5 | Pre-payment
1697 | Are the windows sizes provided in your system / Do you calculate based on my dimensions? | 3 | Pre-payment
1698 | Do you have a slot for tomorrow at [specific time]? | 3 | Pre-installation
1699 | Is there any issue with my email address / Can you fix the communication error? | 3 | No tag
1700 | Can I see a store to visit before booking? / Unless you have a store I can visit | 3 | Pre-payment
1701 | Do you offer trade license/permit approval for workers/EID? | 4 | Pre-installation
1702 | Are the curtains motorized or does the team come to fix the motorization? | 2 | Post-installation
1703 | The team arrived late/weren't they supposed to reach before 11? | 2 | No tag
1704 | The curtains were wrinkled/not clean upon arrival. / How can you make them wrinkle-free? | 2 | Post-installation
1705 | I am requesting a refund because the quality/sizing is wrong / Do you accept returns for refunds? | 4 | Post-installation
1706 | Can I speak to a manager about my issue/feedback? | 3 | No tag
1707 | Do you provide repair services for old curtains? | 2 | Post-installation
1708 | What is the update on my order/visit? | 4 | No tag
1709 | Do you have curtains that reach the floor? | 5 | Pre-payment
1710 | How much is the price/quote for installation and fabric? | 3 | Pre-payment
1711 | Are there any offers or discounts for returning customers? | 2 | Pre-payment
1712 | Can I speak with a sales representative about technical questions before booking? | 1 | Pre-installation
1713 | When will someone call me back? | 4 | No tag
1714 | Can you arrange another fabric selection if the current one is unacceptable? | 1 | Pre-payment
1715 | Do you use specific brands of motors for motorized curtains? | 2 | Pre-payment
1716 | Is it possible to have an appointment after a specific time (e.g., 2pm/3pm)? | 4 | Pre-installation
1717 | Can I see your fabric collection/catalog? | 2 | Pre-payment
1718 | Do you deliver how soon after ordering? | 1 | Pre-payment
1719 | Is it possible to move an installation location? | 3 | Pre-installation
1720 | Can you come any earlier? | 2 | Pre-installation
1721 | Can it be done on site? | 3 | Pre-payment
1722 | Is there an availability for a visit on a specific day/time? | 4 | Pre-payment
1723 | How quickly will the installation be done? | 2 | Pre-installation
1724 | Is this discount applicable? | 2 | Pre-payment
1725 | Do you offer a referral program? | 2 | No tag
1726 | Will the installation require a ladder or scaffolding? | 2 | Post-installation
1727 | Is a site visit required for an order placed today? | 3 | Pre-payment
1728 | Is there a showroom to view the products before purchasing? | 2 | Pre-payment
1729 | Can you send a consultant for a site visit tomorrow? | 3 | Pre-payment
1730 | What are the prices for sheer and blackout curtains on specific window dimensions? | 5 | Pre-payment
1731 | How much will a motorized curtain system cost (motor/track only)? | 2 | Pre-payment
1732 | Do you offer motorized blinds without breaking into the ceiling for power connection? | 3 | Post-installation
1733 | Do you offer semi-sheer or linen sheers? | 3 | Pre-payment
1734 | Do you provide custom measurements for moving or new apartments? | 5 | Pre-installation
1735 | Can I refer a friend to your service? | 1 | No tag
1736 | Are these curtains fixed or can they be removed and taken elsewhere? | 4 | Post-installation
1737 | Can you schedule the installation after 5 pm or on a specific day like Wednesday? | 3 | Pre-installation
1738 | Do you have trade license and emirates ID available for booking confirmation? | 2 | Pre-payment
1739 | Can you send a representative to check a specific item or address? | 5 | Pre-payment
1740 | Does the installation date and time remain confirmed if I reschedule? | 2 | Pre-installation
1741 | Can you adjust the curtain length to be longer than floor-to-ceiling height? | 4 | Post-installation
1742 | Why are available slots suddenly unavailable after previously being available? | 4 | Pre-installation
1743 | What is the price per meter for different fabric types like faux wood or velvet? | 1 | Pre-payment
1744 | How will your team connect the power supply for motorized blinds? | 3 | Post-installation
1745 | Can you do a full refund if you cannot deliver? | 4 | Post-installation
1746 | How can I file a complaint regarding quality or installation issues? | 4 | Post-installation
1747 | Are the curtains washable without fading color? | 4 | Post-installation
1748 | Can you send samples to an office for review before a villa visit? | 4 | Pre-payment
1749 | Can you provide an earlier appointment or an appointment before 12 pm? | 4 | Pre-installation
1750 | How do I recharge wire-free motorized units? | 3 | Post-installation
1751 | Is this timing confirmed? | 7 | Post-installation
1752 | Will your team come today at a specific time? | 5 | Pre-installation
1753 | Is this a valid price? | 2 | Pre-payment
1754 | Are samples available for review? | 2 | Pre-payment
1755 | How can I see your samples again? | 4 | Pre-payment
1756 | What time will you arrive for the visit/measure/installation? | 6 | Pre-installation
1757 | When will I get a refund? | 5 | Post-installation
1758 | Will the installation happen as planned? | 4 | Pre-installation
1759 | Can you come to measure for new curtains? | 3 | Pre-installation
1760 | Is there an express service fee? | 1 | Pre-installation
1761 | How do I confirm my appointment slot? | 4 | Pre-installation
1762 | Do you provide a measurement service? | 3 | Pre-payment
1763 | Are there additional costs to change from wireless to normal motorized blinds? | 3 | Post-installation
1764 | Is the delivery team coming today? | 2 | Post-installation
1765 | Will installation take a long time (e.g., 4 days)? | 5 | Pre-installation
1766 | Can I get curtains without Alexa/motorization features? | 3 | Pre-payment
1767 | Can I shorten existing curtains? Is there a cost for alterations? | 3 | Post-installation
1768 | Will the team come to install today/at this time? | 1 | Post-installation
1769 | Can I schedule/install for a specific date (e.g., tomorrow or Friday)? | 6 | Pre-installation
1770 | Does the quote include installation? | 4 | Pre-installation
1771 | Can I get blackout curtains/fabric? | 5 | Pre-payment
1772 | Do your curtains come with blackout lining included? | 5 | Pre-payment
1773 | How much would a set of size X cost (or price estimate)? | 7 | Pre-payment
1774 | Can I buy curtains without ordering rails/measuring service first? | 2 | Pre-payment
1775 | Do you install high curtains for two-story apartments? | 1 | Pre-payment
1776 | Do standard curtains come with motors? | 4 | Pre-payment
1777 | Is installation included or separate? | 5 | Pre-installation
1778 | Can I pay upfront before the visit? | 3 | Pre-installation
1779 | Can I switch to non-motorized blinds after ordering? | 3 | Pre-payment
1780 | Do you have a buy-back service for curtains? | 2 | Pre-payment
1781 | Do you offer American or wave folding systems? | 3 | Pre-payment
1782 | Can I match the curtain frame color to existing blinds? | 3 | Pre-payment
1783 | Can you show color options? | 3 | Pre-payment
1784 | Can I speak to a person, please? Can we connect today? | 2 | Pre-installation
1785 | Are those prices on the website per meter or what? | 4 | Pre-payment
1786 | Do you make blackout curtains? I am hoping to order blackout rather than light filtering. | 3 | Pre-payment
1787 | Would it be possible to speak with your manager and offer a better price? | 2 | Pre-installation
1788 | Can we do the measurements / selection / visit on Tuesday/Monday/Thursday/Friday/Saturday/Sunday/Tomorrow/Today? What slots do you have? | 3 | Pre-installation
1789 | Can you send some samples? | 2 | Pre-payment
1790 | I need to know the type of the motor. Do you offer Somfy motors? Can we connect today? | 3 | Pre-payment
1791 | How long will it take after measurement / before installation? | 4 | Pre-installation
1792 | What kind of motor type is it? Is it Somfy? | 3 | Pre-payment
1793 | Can you reply to me? Why is it hard to reach you? | 2 | No tag
1794 | Please cancel. I have chosen another company. | 1 | Pre-installation
1795 | The discount offered isn't what was advertised. Can we discuss the price? | 3 | Pre-installation
1796 | Can someone come to fix it? Can you send me your Travis options? | 3 | Post-installation
1797 | Can you arrange an appointment / visit / home visit? | 5 | Pre-payment
1798 | When can I schedule a fitting or installation? | 5 | Pre-installation
1799 | How much does the price increase for new materials? | 3 | Pre-installation
1800 | Can I speak to someone in charge or a supervisor? | 4 | No tag
1801 | Do you accept Apple Pay for online payments? | 3 | Pre-payment
1802 | What is the estimated cost or price for the work/curtains? | 5 | Pre-payment
1803 | Is it possible to reschedule the installation date? | 3 | Pre-installation
1804 | Where are your team/installers coming from? | 4 | Post-installation
1805 | Are the technicians arriving on time? | 3 | Post-installation
1806 | Is there a charge for the home visit? | 3 | Pre-payment
1807 | Can you send me examples of blackout roll curtains? | 5 | Pre-payment
1808 | Do you do repair work on existing curtains and rails? | 1 | Post-installation
1809 | Can I pay with the technician? | 2 | Pre-payment
1810 | Is it possible to install my existing curtains in a new apartment? | 3 | Pre-installation
1811 | Can you share pictures of the curtain styles/options? | 3 | Pre-payment
1812 | Is it possible to pick up payment via card with the team? | 2 | Pre-payment
1813 | Are you offering any current discounts or summer offers? | 1 | Pre-payment
1814 | Do you have fabric options other than polyester? | 3 | Pre-payment
1815 | Which community gate pass do you need for access? | 3 | Pre-installation
1816 | Do you make sunshade roller blinds? | 2 | Pre-payment
1817 | What time are they coming? | 2 | Post-installation
1818 | Can someone visit to measure? | 3 | Pre-payment
1819 | Can I visit/meet someone at the office/lobby? | 3 | Pre-payment
1820 | Do you offer motorised blinds with a plug? | 3 | Pre-payment
1821 | Are your curtains/blinds black-out? | 3 | Post-installation
1822 | Can I make a change to my order or bring samples? | 3 | Pre-installation
1823 | Do you provide fabric samples when visiting? | 3 | Pre-payment
1824 | Are installation appointments free of charge? | 3 | Pre-installation
1825 | Is there a problem with my current installation (stuck, short, uneven)? | 3 | Post-installation
1826 | Can we arrange the visit in the afternoon/evening? | 3 | Pre-installation
1827 | Do you have samples of blackout curtains or a website to choose from? | 4 | Pre-payment
1828 | Is it possible to take off old curtains for installation of new ones? | 4 | Post-installation
1829 | Are blackout curtains available in linen and cotton materials? | 2 | Pre-installation
1830 | Can I give you another person's contact number as they will be handling it? | 3 | Pre-installation
1831 | Can we schedule for a different time (or morning/afternoon)? | 3 | Pre-installation
1832 | Is this visit free if I don't order? | 3 | Pre-payment
1833 | Will the blinds/curtains be blackout? | 3 | Pre-payment
1834 | What is the cost for customization/modification/installation? | 5 | Pre-payment
1835 | Can I make it after 4:30? | 2 | Pre-installation
1836 | Can you give me details regarding this coupon? | 1 | Pre-payment
1837 | What do you mean by not offering outdoor, then why are you sending your guy for a visit? | 6 | Pre-payment
1838 | Roughly how much it may cost for this? | 4 | Pre-payment
1839 | Can I just share the quote so you know the fabric I picked? | 2 | Pre-payment
1840 | Please include fabric for sheer and fabric for main curtain. | 1 | Pre-payment
1841 | Can we do it on Saturday please? | 1 | Pre-installation
1842 | And of these options, which are blackout? | 3 | Pre-payment
1843 | Would it be possible to ask your agent to visit me to choose the fabric of the curtains plz | 5 | Pre-payment
1844 | We would like to proceed please, but we would like to change the colour of the bedrooms blinds… is it possible to have that revised? | 3 | Post-installation
1845 | When can he come? | 6 | Pre-installation
1846 | DRAPEWELL comes tomorrow or you have another bad suprise to announce ? | 2 | Pre-installation
1847 | Can u call now | 7 | Pre-payment
1848 | Do you have availability this coming Friday for a consultation? | 1 | Pre-payment
1849 | Hi, is that a blackout lining? Or same just a double layer? | 3 | Pre-payment
1850 | Can you check with the customer to update me on this | 7 | Pre-payment
1851 | Also how long does it typically take for delivery once ordered? | 2 | Pre-payment
1852 | Hey regarding the one window for the kitchen the can visit us at Nad Al Sheba 4 home to choose because the have the sizes already so no need to go all the way to al aweer | 2 | Pre-payment
1853 | Do you have 100 %? | 1 | Pre-payment
1854 | Will your team call when they are on their way? | 3 | Pre-installation
1855 | What time can you arrive please? | 2 | Pre-installation
1856 | Can you please assign someone else and send | 3 | Pre-payment
1857 | For the motorized curtain it's not blinds it proper curtains right? | 4 | Pre-installation
1858 | Can you please show us all three options in full screen so we can see all of them | 1 | Pre-installation
1859 | Any chance for tomorrow? | 3 | Pre-payment
1860 | And I need a refund | 3 | Post-installation
1861 | Where is trade license | 3 | Pre-installation
1862 | I want to reschedule it | 1 | Pre-installation
1863 | Can we schedule it for Friday? | 3 | Pre-payment
1864 | No permit. | 5 | Pre-installation
1865 | ok lets proceed with the last quote | 4 | Pre-payment
1866 | Any information regarding changing the color of the curtain? | 3 | Pre-installation
1867 | I think? Please ask him | 4 | Pre-payment
1868 | Can I speak with someone for consultation | 3 | Pre-payment
1869 | And u do payment installment for curtains? | 2 | Pre-payment
1870 | Hi! I received the order (#[number]) confirmation email yesterday and just wanted to check that everything is in order and that production has started. Could you please let me know when I can expect the curtains to be delivered? Is it possible to confirm the expected delivery date? | 2 | Pre-installation
1871 | What time are you available Tomorrow? Dubai, nad al Sheba area | 1 | Pre-installation
1872 | Need call back on issue with your installation | 2 | Post-installation
1873 | Can they bring samples ? To see colors | 3 | Pre-installation
1874 | Hi! Any updates from your team? | 2 | Post-installation
1875 | I paid 50-% now Oth half I Can Pay online when done ? | 2 | Pre-installation
1876 | Can you come dubai hills today | 2 | Pre-installation
1877 | And how much Time | 1 | Post-installation
1878 | We we schedule via WhatsApp? | 2 | Pre-installation
1879 | Available also fabric curtains? | 2 | Pre-payment
1880 | Could you share ? | 1 | Pre-installation
1881 | Not interested thanks maybe in the future . Price was above expectation | 1 | Pre-payment
1882 | My payment was done Monday | 3 | Pre-installation
1883 | Hi I still didn't receive new quote | 3 | Pre-payment
1884 | Sorry, is there anyway they can please come on Monday? | 1 | Pre-installation
1885 | Hi, I am the customer someone to put up my curtains today between 1-2, can you tell me what time I can expect them? My address is their address. | 2 | Pre-installation
1886 | My address is B1-03 Meydan south villas. Thanks the customer | 8 | Pre-installation
1887 | but I want to pay before 5 Pm | 3 | Pre-payment
1888 | can you install the normal curtains on Monday | 3 | Pre-installation
1889 | Is for tomorrow or Saturday or can I choose | 2 | Pre-installation
1890 | I see... Okay, when your team is able to come to do the consultation visit? ☺️ | 3 | Pre-installation
1891 | 2- can you please share invoice | 1 | Post-installation
1892 | 1- When will they come to fix the curtain | 1 | Post-installation
1893 | Can you bring fabric samples to show me? | 4 | Pre-installation
1894 | Can we reschedule the appointment to a different day or time? | 4 | Pre-installation
1895 | How long will installation take / How many days do you need to make the curtains? | 1 | Pre-installation
1896 | Do you have a catalogue or customize colors? | 3 | Pre-payment
1897 | Does this price include fitting and installation? | 7 | Pre-installation
1898 | Can I pay after moving in / later when I am back in the room? | 3 | Pre-installation
1899 | Will a team member contact me or come to the house? | 4 | Pre-payment
1900 | Can we install the curtains on Friday as well? | 4 | Pre-installation
1901 | Is there an extra cost for a home visit or if I asked for it earlier? | 4 | Pre-payment
1902 | Will someone else be available to come if the usual team is busy? | 3 | Pre-installation
1903 | Can you send me the trade license and installer IDs for security access? | 2 | Pre-installation
1904 | Does the price include the motor and bridge for my existing blind? | 2 | Post-installation
1905 | Do you provide work permits/installation certificates for building management? | 3 | Pre-installation
1906 | Do you cover this area (Sharjah/Dubai/etc.)? | 2 | Pre-payment
1907 | Why is there a delay with my delivery or installation? | 5 | Pre-installation
1908 | Can I get the new quotation sent to me? | 4 | Pre-payment
1909 | When will the refunds be processed/appearing in my account? | 4 | Post-installation
1910 | Do you offer alterations to existing curtains/blinds? | 3 | Post-installation
1911 | Can I add/change the fabric after placing an order? | 2 | Pre-installation
1912 | What materials/fabrics do you offer (sheer, blackout, etc.)? | 4 | Pre-payment
1913 | Are there any issues with the installation (e.g., wrong color, wrong size)? | 3 | Post-installation
1914 | Can I pay for the service in installments? | 2 | Pre-installation
1915 | How can I check your fabric samples online/in person? | 3 | Pre-payment
1916 | Do you deliver to my location (e.g., Damac Lagoons)? | 2 | Pre-payment
1917 | Is there a payment link to complete the purchase? | 2 | Pre-installation
1918 | Do I need to pay for the visit/measurement first? | 2 | Pre-payment
1919 | Will you send the same team for the installation? | 3 | Pre-installation
1920 | When will you deliver the remaining blinds/curtains? | 2 | Pre-installation
1921 | Is there a discount available for repeat customers? | 5 | Pre-payment
1922 | Do you accept returns or replacements for damaged curtains? | 4 | Post-installation
1923 | Do you offer a free fabric catalog? | 8 | Pre-payment
1924 | Are your staff available to provide a quote after visiting the new apartment? | 5 | Pre-payment
1925 | Can you install only the motor without the rail or curtain? | 2 | Post-installation
1926 | How long does it take to fix or replace a malfunctioning curtain track? | 4 | Post-installation
1927 | Can we do the visit at a specific time (e.g., 2 pm)? | 7 | Pre-installation
1928 | Can I see the fabric colors in person before buying? | 2 | Pre-payment
1929 | Is tax included in the quoted price? | 1 | No tag
1930 | Can someone come to do measurements or installation? | 6 | Pre-installation
1931 | Is a free visit available for new orders? | 5 | Pre-installation
1932 | What is the cost/price of these curtains or blinds (including specific models/options)? | 3 | Pre-payment
1933 | Are you offering a discount for multiple villas? | 1 | Pre-payment
1934 | Will the technician visit on this date/time? | 7 | Post-installation
1935 | Will you call back if I cannot pick up the phone? | 2 | Post-installation
1936 | Do you install blackout/sheer curtains (and specific motor options)? | 3 | Post-installation
1937 | Can we change the fabric/style to something else? | 3 | Pre-payment
1938 | Is installation for these windows available tomorrow/next week? | 5 | Pre-installation
1939 | Why is there a delay in my appointment/visit? | 7 | Post-installation
1940 | What is the estimated duration for the job/installation? | 3 | Pre-installation
1941 | Can I visit on a weekend? | 4 | Pre-installation
1942 | I am available on weekends. | 4 | Pre-installation
1943 | How much does the site visit cost? | 3 | Pre-payment
1944 | Will you be visiting tomorrow? | 4 | Pre-installation
1945 | When will your team arrive/visit? | 4 | Post-installation
1946 | Can you let them come at [specific time]? | 4 | Pre-installation
1947 | Is it possible to schedule for Friday afternoon? | 5 | Pre-installation
1948 | Do you have any slots available tomorrow evening? | 3 | Pre-installation
1949 | How much will it cost approximately (for blackout/sheer curtains)? | 4 | Pre-installation
1950 | Do you sell curtain rails separately from the fabric? | 1 | Pre-installation
1951 | Where can I find the 30% discount/offer? | 2 | Pre-installation
1952 | Do you have a catalogue or fabric samples available to view before meeting? | 4 | Pre-installation
1953 | Can I pay by installment? | 2 | Pre-installation
1954 | Can I use Tabby/Tap for payment? | 2 | Pre-installation
1955 | When will I receive the curtains if I pay today? | 2 | Pre-installation
1956 | Can you install manual operation alongside a motorized system? | 2 | Pre-installation
1957 | What types of blinds are offered? | 4 | Pre-payment
1958 | Can I book an appointment for Monday? | 3 | Pre-installation
1959 | When is the next available time slot? | 3 | Pre-installation
1960 | What is the approximate price/cost of the curtains/blinds/pelmet? | 5 | Pre-installation
1961 | Can I send a fabric sample or photo to check if it is available? | 7 | Pre-installation
1962 | Do you sell/install blackout/sheer/linen/acoustic curtains? | 5 | Pre-payment
1963 | Can you help me move/adjust existing curtains to a new place? | 3 | Pre-installation
1964 | Do you clean or repair/install the curtain hardware? | 3 | Pre-installation
1965 | Can I see a catalog or photos of your options? | 3 | Pre-installation
1966 | Why is there a delay/cancellation for my scheduled visit? | 2 | Pre-installation
1967 | Can you send an update regarding my order? | 3 | Pre-installation
1968 | I want to cancel my order/bookings. | 2 | Pre-payment
1969 | Can I get a discount? | 3 | Pre-payment
1970 | Can I pay now for my order? | 1 | Pre-payment
1971 | I want a refund. | 2 | Post-installation
1972 | Can you send me a payment link? | 2 | Pre-payment
1973 | Do you install curtains in Sharjah? | 2 | Pre-payment
1974 | Can I get a feedback (or reference)? | 5 | Pre-payment
1975 | Is it possible to schedule an appointment for tomorrow/Thursday/Tuesday/etc.? | 3 | Pre-payment
1976 | Did you receive my payment? | 3 | Pre-installation
1977 | Can I get a refund (for removal/cancellation/difference/overcharge)? | 3 | Post-installation
1978 | Can I choose the fabric color/options before installation? | 3 | Pre-payment
1979 | Do you provide curtain ties/accessories with the curtains? | 3 | Post-installation
1980 | Can you send better photos/catalogue of the fabric? | 3 | Pre-payment
1981 | Do the curtains come with OEKO-TEX Standard 100 certification? | 2 | Pre-payment
1982 | Will someone visit my place today (or to take measurements)? | 1 | Pre-payment
1983 | Where can I buy replacement end caps for the tracks? | 4 | Post-installation
1984 | How long will installation take / how do you handle removal and new installation in one trip? | 4 | Pre-installation
1985 | Will you be able to install curtains within a specific timeframe (e.g., Thursday/Friday)? | 3 | Pre-installation
1986 | Is motorized roller blind available? | 1 | Pre-payment
1987 | Will you send a supervisor or is there an issue with the current installation quality (e.g., alignment, fabric quality)? | 1 | Post-installation
1988 | Can we change/edit/remove items from our quote/order? | 2 | Pre-installation
1989 | Do you include installation in the price (e.g., ladder rental)? | 4 | Pre-payment
1990 | Are your curtains colored on both sides? | 3 | Pre-payment
1991 | What are your working hours/availability for visits? | 4 | Pre-payment
1992 | Are other materials/colours offered in the online booklet? | 3 | Pre-payment
1993 | Do you need a visit to give a quotation? | 5 | Pre-payment
1994 | Is your website quotation accurate pricing? | 4 | Pre-payment
1995 | Do you purchase used curtains? | 5 | Pre-payment
1996 | Can we do a measurement visit on a specific date/time? | 3 | Pre-installation
1997 | Do you accept cash payment? | 3 | Pre-payment
1998 | What is the lead time after measurement before preparation/installation? | 4 | Pre-installation
1999 | Do you sell upholstery fabrics? | 2 | Pre-payment
2000 | Can we confirm if an installation appointment is still standing? | 4 | Pre-installation
2001 | How many days after measurement does production take? | 2 | Pre-installation
2002 | Can you share pictures of completed installations? | 2 | Pre-payment
2003 | How long after measurement do you need to prepare the order? | 3 | Pre-installation
2004 | Can I pay via bank direct deposit? | 2 | Pre-payment
2005 | Is there a discount for multiple curtains (e.g., 3 rooms)? | 8 | Pre-payment
2006 | Do you have Roman blinds available? | 2 | Pre-payment
2007 | Is this a home visit service or just sales? | 3 | Pre-payment
2008 | Can someone from the team call me regarding my request? | 2 | Pre-installation
2009 | Do you have blinds with remote control? | 1 | Pre-payment
2010 | Do you offer a designer commission for interior designers? | 1 | Pre-payment
2011 | Do you offer a discount on selected items or generally? | 3 | Pre-payment
2012 | Do you offer WiFi boxes? | 2 | Pre-payment
2013 | Can I speak to a person instead of AI/Chatbot? | 4 | Pre-installation
2014 | Do you have Velcro blackout curtain systems (hook-and-loop tape)? | 2 | Pre-payment
2015 | Can I send a picture of the colour I chose to be matched? | 2 | Pre-payment
2016 | Can someone contact me regarding curtains for the living room and bedroom? | 3 | Pre-installation
2017 | Do you offer designer commissions or partnerships with content creators? | 2 | Pre-payment
2018 | Why was payment time not clarified? | 4 | Pre-installation
2019 | Can you show me the difference? | 6 | Pre-payment
2020 | Do you provide/install curtains for other locations if I move? | 3 | Pre-installation
2021 | How can I reach someone to speak with? | 1 | Pre-payment
2022 | Will you bring fabric samples for my bedroom? | 2 | Pre-payment
2023 | Can I purchase just new curtain rails if mine are broken? | 2 | Pre-payment
2024 | Can I pay cash instead of using payment links? | 4 | Pre-installation
2025 | Do you offer special rates for Paymob Payment Links? | 2 | Pre-payment
2026 | What motor options do you have available? | 2 | Post-installation
2027 | Are visits available for tomorrow? | 5 | Pre-payment
2028 | How quickly can you install curtains? | 3 | Post-installation
2029 | Where is your office/location in Dubai? | 2 | Pre-payment
2030 | What price is available for discount? | 2 | Pre-payment
2031 | How long does it take to get curtains installed? | 2 | Post-installation
2032 | Do you have sheer options with variety? | 3 | Pre-payment
2033 | Is there a battery remote available? | 1 | Post-installation
2034 | What is the delivery cost with express delivery? | 2 | Pre-payment
2035 | Do you provide a free or on-charge home visit? | 5 | Pre-payment
2036 | Do you offer a refund if the product or service is not satisfactory? | 2 | Post-installation
2037 | How has your price changed from the original quote? | 6 | Pre-installation
2038 | What does a 5 channel system mean in curtains? | 6 | Pre-payment
2039 | Do you provide digital catalogs? | 2 | Pre-payment
2040 | Can we finish fabric selection later if we didn't complete it yesterday? | 3 | Pre-payment
2041 | What is the price for these items? | 3 | Pre-payment
2042 | Is the estimated quote per room or total? | 4 | Pre-installation
2043 | Can you give me a discount to match market rates? | 4 | Pre-payment
2044 | Do you make curtains to measure? | 4 | Pre-payment
2045 | Is there availability for tomorrow? | 3 | Pre-installation
2046 | Can you ask your team to continue working on the quote? | 4 | Pre-payment
2047 | Is there a discrepancy between the advertised discount and what was given? | 2 | Pre-payment
2048 | Does this estimate include installation costs? | 3 | Pre-payment
2049 | Can you provide a new quote for specific dimensions and curtain types? | 3 | Pre-payment
2050 | Are alterations to size possible? | 2 | Post-installation
2051 | What time can I schedule a visit tomorrow? | 3 | Pre-payment
2052 | Where can I view the catalog or samples online? | 2 | Pre-payment
2053 | Can I arrange installation a few days after payment? | 5 | Pre-installation
2054 | What is the reason for your slow response times? | 6 | No tag
2055 | Can I get a PDF of my quote? | 2 | Pre-payment
2056 | Do you need my trade license and ID for entry? | 1 | Pre-installation
2057 | How quickly can you complete the installation if I move ahead today? | 2 | Pre-installation
2058 | Is it possible to obtain the necessary permits for installation? | 2 | Pre-installation
2059 | Where are your technicians based? | 4 | No tag
2060 | What is the closest available date for a visit? | 4 | Pre-payment
2061 | Do you offer installation only (delivery/installation without purchase)? | 1 | Pre-payment
2062 | Can I have more details about the curtains you do? | 2 | Pre-payment
2063 | What is an American pleat and what is wave style? | 2 | Pre-payment
2064 | How long does it take to make and install these blinds? | 2 | Pre-installation
2065 | Can I request a refund? | 3 | Post-installation
2066 | Do you provide services in Sharjah/Al Nahda? | 4 | Pre-payment
2067 | Do you operate in Al Ain? | 2 | Pre-payment
2068 | What kind of motor is included in the quote? | 3 | Post-installation
2069 | Do I need to pay for fabric alteration? | 4 | Post-installation
2070 | How does this affect price? | 6 | Pre-payment
2071 | Do you have any other contact? | 3 | Pre-payment
2072 | Is that the best price possible? | 3 | Pre-payment
2073 | I need to apply for a working permit for your team to be able to attend and install the curtains. | 3 | Pre-installation
2074 | Who was talking to me yesterday? | 1 | Pre-payment
2075 | Do you have any service that I can use to move some of them and adjust? | 3 | No tag
2076 | What payment methods do you offer? | 2 | Pre-payment
2077 | Which systems do you have for auto curtains? | 5 | Post-installation
2078 | Can this visit be done on the weekend? | 3 | Pre-installation
2079 | Can you send pictures of all the windows (or catalog/photos of chosen fabrics)? | 4 | Pre-payment
2080 | What is the material/price of the curtains? | 2 | Pre-payment
2081 | Can you come to my apartment/place tomorrow (or early morning)? | 7 | Pre-installation
2082 | Can I book a free home visit (site consultation)? | 4 | Pre-payment
2083 | Can you send/install motor/roller/blind curtains? | 4 | Post-installation
2084 | Are you offering automatic blinds for skylights? | 1 | No tag
2085 | Can I cancel/reschedule/install all curtains on the same day (or specific date)? | 5 | Pre-installation
2086 | How long does it take from order to installation (production time)? | 3 | Post-installation
2087 | Can I get an estimate using developer's floor plan/sizes? | 4 | Pre-payment
2088 | Do you offer tie-backs? | 5 | Post-installation
2089 | How can I speak to the person that visited my location/sent a quote? | 4 | Pre-payment
2090 | Can you send someone for fixing installation issues (creases/broken brackets)? | 3 | Post-installation
2091 | Can I get a sales visit again? | 3 | Pre-payment
2092 | Can we do a quotation please | 5 | Pre-payment
2093 | Can you delay my installation? | 3 | Pre-installation
2094 | When can I expect to be contacted with information (e.g., fabric colors, delivery)? | 5 | No tag
2095 | Is there availability for someone to come by to measure? | 4 | Pre-payment
2096 | Would you quote me for full blackout as well living room? | 5 | Pre-payment
2097 | Hi. Can I get phone number i can call? | 2 | Pre-installation
2098 | I want clarify my request is available | 2 | Pre-installation
2099 | Are weekends available for visits/appointments? | 3 | Pre-installation
2100 | Is it possible to reschedule for an earlier time? | 2 | Pre-installation
2101 | Can you send/issue/share/send again the quote/price/bill? | 3 | Pre-payment
2102 | What time in the evening would you be available to tomorrow evening | 6 | Pre-installation
2103 | What time is the team back online? | 3 | Post-installation
2104 | What time is the team coming/visit confirmed? / When will they arrive? | 5 | Pre-installation
2105 | Can someone call me urgently / Can you please call me? / How do I get a driver's or supervisor's contact number? | 3 | Pre-installation
2106 | Can you change the sheer fabric to a plain, rustic one without brown marks? | 3 | Pre-installation
2107 | Why is the cost for two windows double the expected amount? | 3 | No tag
2108 | What is an estimate price for a motorized roller blind with side recesses and Somfy motor including installation? | 2 | Pre-payment
2109 | I received no response/No one contacted me for my issue. | 3 | Pre-payment
2110 | Can I delete my stored credit card? | 3 | No tag
2111 | What is the maximum price for linen curtains? | 2 | Pre-payment
2112 | Do you have side extensions/extra fabric available? | 3 | Pre-payment
2113 | Do you provide temporary curtains while repairs are being done? | 2 | Post-installation
2114 | Do you provide curtain rods? | 3 | Pre-payment
2115 | What is this code for sorry? | 2 | Post-installation
2116 | Who do I contact if the team is late or no-show? | 3 | Post-installation
2117 | Do you have a material like this that's a bit more translucent? | 3 | Pre-payment
2118 | Is there a cord to pull for the big curtains installed by your team? | 1 | Pre-payment
2119 | Salam, do you offer services in Dibba fujierah? | 2 | Pre-payment
2120 | How is this possible ? | 7 | Pre-payment
2121 | What are the prices for different styles like sheer, blackout, and American pleat blinds? | 5 | Pre-payment
2122 | Why was this specific curtain order not completed? | 3 | Pre-installation
2123 | Are we looking for a quote for a rental property in Palm Jumeirah with specific requirements? | 3 | Pre-payment
2124 | Can they come in the morning since I will not be home at 12:30? | 4 | Pre-installation
2125 | Did the team reach the apartment yet? | 4 | Post-installation
2126 | What is the timeframe given for customers to respond to order summaries before they are considered confirmed? | 2 | Pre-installation
2127 | Few questions, will this include like this for the curtains? | 2 | Pre-payment
2128 | Are the tracks installed correctly/straight? | 4 | Post-installation
2129 | How much would it cost to rush the production? | 1 | Pre-installation
2130 | Are business license and ID of the crew available? | 1 | Pre-installation
2131 | Can someone give me a callback? | 1 | Pre-installation
2132 | Will 30 minutes be enough for installation in a three-bedroom and three-hall villa? | 2 | Pre-installation
2133 | Are the installed curtains motorized even for small windows? | 2 | Pre-payment
2134 | Do you bring heavy tools? | 3 | Post-installation
2135 | How much is the cost/quote? | 6 | Pre-payment
2136 | What time will the installation team arrive or are they on the way? | 10 | Pre-installation
2137 | Are there any available slots today/tomorrow/this weekend? | 4 | Pre-installation
2138 | What will be estimated price for window? | 3 | Pre-payment
2139 | so i reckon no availabilities for tomorrow? | 2 | Pre-installation
2140 | Can we do either 1-2pm, or after 5pm? | 4 | Pre-installation
2141 | Hi the customer per metre square | 3 | Pre-payment
2142 | Can you provide a tax invoice/bill? | 1 | Pre-installation
2143 | Will you accept cash or send a payment link? | 4 | Pre-installation
2144 | What is the total cost to remove, alter, and reinstall curtains in a new place? | 4 | Pre-payment
2145 | What is the cost without remote control? | 5 | Post-installation
2146 | What is the median time to a real answer for complaints arising from post-payment stages? | 5 | Post-installation
2147 | Are the curtains free from strong chemical smells or synthetic odors? | 1 | No tag
2148 | Since October 10 is too late for curtain-only installation, can we put it back to tomorrow morning at 10:30 AM? | 2 | Pre-installation
2149 | Today appointment, what time? | 1 | Pre-installation
2150 | Can you please give me a price quote? | 1 | Pre-payment
2151 | Who will be the team member coming? Can I verify the ID and license details of the technician? | 3 | Pre-payment
2152 | Do u have that option? | 2 | Pre-payment
2153 | I'd rather skip the catalog. Could you please just tell me how much your cheapest plain beige blackout curtains would cost for my window, including the track and installation? | 8 | Pre-payment
2154 | What is the price range for curtains/blinds of size X by Y? | 1 | Pre-payment
2155 | Do you offer wall-mounted hooks or Velcro options? | 2 | Pre-payment
2156 | This will be easily your 6th visit, could be Pre | 2 | Pre-payment
2157 | Why did I get the quote? | 4 | Pre-payment
2158 | Is the installation confirmed for tomorrow? | 2 | Pre-installation
2159 | Are you available at [specific time, e.g., 10 am, 5 pm, 1.50 PM]? | 3 | Pre-installation
2160 | Are there other fabric/material options besides the standard ones shown? | 4 | Pre-payment
2161 | What are the Standard and Premium estimates for sheer + blackout tracks? | 4 | Pre-payment
2162 | What is the price for sheers with specific dimensions (e.g., 330 x 250cm)? | 3 | Pre-payment
2163 | Can I install one roller blind on a specific day (Friday)? | 6 | Pre-installation
2164 | Do you offer mesh window coverings? | 4 | Pre-payment
2165 | Can you install pelmets on top of curtains? | 1 | No tag
2166 | Do you install poles/brackets? How much to replace them? | 3 | No tag
2167 | How does Drapewell handle the measurement and fitting for different types of homes (high-rises vs. villas)? | 5 | Pre-payment
2168 | Will you cancel my order with a full refund if you do not install all my curtains in the next two days? | 3 | Post-installation
2169 | I think there is a difference on both catalogs. | 5 | Pre-payment
2170 | Can you do Xpm? | 1 | Post-installation
2171 | Can you provide the updated price including sheer curtains, curtain tracks, fabric stitching, and installation? | 4 | Pre-payment
2172 | Can you confirm the fitting slot for Monday? | 4 | Pre-installation
2173 | Can you send technician details so I can get a gate pass? | 3 | Pre-payment
2174 | Can you send me videos of the product's function? | 2 | Pre-payment
2175 | Does the company offer installment payment plans for orders? | 2 | Pre-payment
2176 | Are there flexible advance payment options available, such as paying a percentage upfront with the balance due later? | 3 | Pre-payment
2177 | Is a free site visit arranged before providing a quotation to ensure accurate pricing? | 2 | Pre-payment
2178 | Will the installation team arrive at a specific time window or on a specific date provided by the customer? | 10 | Pre-installation
2179 | Does the company require specific documents, such as a permit for work, before installing curtains in certain areas? | 2 | Pre-installation
2180 | Is a preliminary quote available via WhatsApp for locations where service is not currently offered? | 2 | Pre-payment
2181 | What are the service charges for altering existing curtains and reinstalling them at a new location? | 3 | Pre-installation
2182 | Are side returns included as part of the standard curtain order or is it an extra feature? | 2 | No tag
2183 | Are customers allowed to use their own fabric for curtain installations? | 3 | No tag
2184 | What percentage discount is offered based on the order amount? | 2 | Pre-payment
2185 | How are customer appointments or site visits scheduled? | 5 | Pre-installation
2186 | Do you install curtains purchased from other retailers? | 3 | No tag
2187 | Can you install existing curtains on tracks provided by a third party or bought separately? | 3 | No tag
2188 | Is a free home visit offered to new customers? | 3 | Pre-payment
2189 | What happens if the team does not reach your location on the scheduled date? | 8 | Post-installation
2190 | Do you provide curtain tracks separately without curtains? | 5 | Pre-installation
2191 | Can motorised blinds be installed in an existing room using a separate remote control purchase? | 5 | Pre-payment
2192 | How much does motorisation cost as an add-on service? | 2 | Post-installation
2193 | Are discounts applied based on the total order value before or after payment? | 3 | Pre-payment
2194 | Does the company offer a guarantee on their products? | 4 | Post-installation
2195 | What discount percentage applies to an order within the specified price range? | 2 | Pre-payment
2196 | What information must a customer provide to book a free home visit? | 3 | Pre-payment
2197 | Do curtain tracks come separately or are they part of a package? | 2 | No tag
2198 | What control options are confirmed for the WT blind model? | 3 | Pre-payment
2199 | Are customers guaranteed specific installation time slots, or are these subject to availability? | 4 | Pre-installation

### Tab: Approved (6)

#### A1. What was the original business venture that led to the creation of Drapewell?
Tag: Pre-payment · Sources: 2 · Approved: 2026-11-21T08:47:06.076419Z

**The original business venture that led to the creation of Drapewell was MAKAN**, a furnishing service launched in 2021. After facing "all the hassle existing with curtains installations", the founders decided to launch Drapewell as a sister company "to provide a hassle-free and transparent curtains service." This decision came after they realized the difficulties involved in curtain installations while running MAKAN.

Sources:
[1] FAQS - Drapewell (website) — General — "We are a team of furnishing enthusiasts, who launched first MAKAN in 2021 in the UAE, a furnishing service allowing you to furnish your home without hassle. After realizing all the hassle existing with curtains installations, we decided to launch Drapewell, a sister company of MAKAN, to provide a hassle-free and transparent curtains service."
[2] FAQS - Drapewell (website) — General — "We are a team of furnishing enthusiasts, who launched first MAKAN in 2021 in the UAE, a furnishing service allowing you to furnish your home without hassle. After realizing all the hassle existing with curtains installations, we decided to launch Drapewell, a sister company of MAKAN, to provide a hassle-free and transparent curtains service."

#### A2. What happens during the installation process regarding hardware and alignment?
Tag: Post-installation · Sources: 4 · Approved: 2026-11-21T08:46:38.050796Z

Our team handles all aspects of the installation, including hardware, alignment, drilling, mounting tracks, rails, hanging curtains, dressing folds, and ensuring level brackets and correct fixings.

This process covers:
* **Hardware:** Tracks, rails, mountings, fittings, and correct fixings are provided by our own installers and never added as an extra charge on the invoice.
* **Alignment:** The installation ensures curtains glide perfectly and smoothly, with fabrics that fall straight, even hems, perfect folds, and a tidy finish every time. This is achieved through precise measurements taken at your location.
* **Process:** Our own installers mount tracks, rails, and curtains cleanly as part of a single visit that includes no separate booking or hidden fees.

We avoid issues like uneven hems, fabrics not falling straight, hardware loosening after a few weeks, or gaps and sizing problems that can occur with DIY or non-custom solutions.

Sources:
[1] Curtains in Dubai - Best Price in UAE - Drapewell (website) — Smooth Installation and Lasting Quality — "With professional curtain installation, you never have to worry about drilling, alignment, or hardware. Our expert installers make sure every detail is done right, so your curtains glide perfectly"
[2] Curtain installation dubai - Drapewell (website) — Free home visit — "Level brackets, correct fixings and a tidy finish every time."
[3] Curtains and Drapes Dubai – Transform your interiors with blackout and sheer curtains today (website) — Why professional curtain installation matters — "Do-it-yourself installation often leads to uneven hems, fabrics that don’t fall straight, or hardware that loosens after a few weeks. Professional installation avoids these issues. Our team measures every window with accuracy and secures the fittings so that your **curtains in Dubai** glide smoothly and look perfect from day one."
[4] Curtain installation dubai - Drapewell (website) — Free home visit — "Our own installers mount tracks, rails and curtains cleanly. Included in your order, never an added line on the invoice."

#### A3. How can customers choose fabrics before purchase without visiting a physical store?
Tag: Pre-installation · Sources: 3 · Approved: 2026-11-21T08:44:29.154183Z

- Super simple. You book a slot online, and one of our experts shows up at your place with samples, fabric ideas, and a measuring tape. We help you choose the right curtains for your space, take all the measurements, and send you a quote. It’s quick, helpful, and totally free.

You can also touch and compare over 700 fabrics during the visit.
- We bring 700+ fabrics to your door, so you can touch, compare, and choose on the spot.

If you prefer, you may adjust your selection before making payment; after payment, you have a 24-hour window to request changes.
- Yes, you can adjust your selection before making payment. After payment, you have a 24-hour window to request changes.

Sources:
[1] FAQS - Drapewell (website) — General — "Super simple. You book a slot online, and one of our experts shows up at your place with samples, fabric ideas, and a measuring tape. We help you choose the right curtains for your space, take all the measurements, and send you a quote. It’s quick, helpful, and totally free."
[2] Curtains and Drapes Dubai – Transform your interiors with blackout and sheer curtains today (website) — Curtain installation in Dubai that’s actually easy — "We bring 300+ fabrics to your door, so you can touch, compare, and choose on the spot."
[3] FAQS - Drapewell (website) — General — "Yes, you can adjust your selection before making payment. After payment, you have a 24-hour window to request changes."

#### A4. Does Drapewell offer motorized window treatment options and what features do they include?
Tag: Pre-installation · Sources: 4 · Approved: 2026-11-21T08:42:30.598590Z

Yes, Drapewell offers motorized window treatment options. These systems allow you to open and close curtains or blinds via remote, phone, or voice command to control light and privacy at the touch of a button. Additionally, they feature child-safe cordless operation, can operate on a timer to reduce cooling costs, and provide up to 25 percent cooling savings in Dubai's climate.

Sources:
[1] Curtains in Dubai - Best Price in UAE - Drapewell (website) — Innovation Meets Everyday Comfort — "Open and close your curtains with a remote, your phone, or even your voice. It’s comfort made effortless. Perfect for high windows or wide glass walls, motorized systems give you control over light and privacy at the touch of a button."
[2] Pros & Cons of Automatic Window Treatments - Drapewell (website) — Conclusion — "Drapewell handles design, motor setup and app pairing in a single process—from consultation to installation."
[3] Pros & Cons of Automatic Window Treatments - Drapewell (website) — "Unlike manual rods, automated drapes open, close and tilt on a timer—cutting glare, shielding fabrics and trimming 15 percent off cooling costs during DEWA peak hours (Emirates Energy Lab, 2023)."
[4] Motorized Blinds Dubai: The Future of Home Automation - Drapewell (website) — Conclusion — "Expect up to 25 percent cooling savings, child-safe cordless operation, and resale appeal that matches the city’s smart-tech obsession."

#### A5. What types of window treatments does Drapewell offer beyond standard curtains?
Tag: Pre-installation · Sources: 4 · Approved: 2026-11-15T06:24:09.581648Z

** ** Beyond standard curtains, Drapewell offers blackout curtains, sheer curtains, semi blackout curtains, wave curtains, blinds (including zebra blinds), and custom drapes.

- **Blackout curtains**: These block out the sun to keep rooms cool and help with privacy. They are a favorite choice for bedrooms.
- **Sheer curtains**: These create a bright, airy feel while still offering privacy. Ideal for living rooms.
- **Semi blackout curtains**: These create a bright, airy feel while offering more privacy than sheer curtains.
- **Wave curtains**: These provide an elegant, flowing look for a modern touch and are known to move smoothly and hang perfectly.
- **Blinds/Zebra blinds**: These offer precision light control. Zebra blinds are included in our collections.

Sources:
[1] Curtains in Dubai - Best Price in UAE - Drapewell (website) — A Modern Approach to Curtains in Dubai — "If you’re looking for privacy and light control, our blackout curtains are a favorite choice."
[2] Curtains and Drapes Dubai – Transform your interiors with blackout and sheer curtains today (website) — More than a service. It’s part of the package — "From **blackout curtains** for bedrooms to **sheer curtains** for bright living rooms and **wave curtains** for a modern touch,"
[3] Custom Curtains in Dubai – Tailor Your Style with Custom Curtains, Blinds and Drapes - Drapewell (website) — "From soft, flowing **custom drapes** that frame a living room with elegance to sleek, functional **custom blinds** that give you precision light control,"
[4] Curtains in Dubai - Best Price in UAE - Drapewell (website) — A New Standard for Curtain Design in the UAE — "Each collection, from blackout curtains to zebra blinds,"

#### A6. Which cities are served by Drapewell' curtains and blinds services?
Tag: Pre-installation · Sources: 1 · Approved: 2026-11-15T06:22:26.297083Z

Drapewell serves homes in Dubai and Abu Dhabi. The company operates within the UAE and provides services tailored to these cities.

Sources:
[1] Curtains in Dubai - Best Price in UAE - Drapewell (website) — A Modern Approach to Curtains in Dubai — "Drapewell offers one of the most diverse selections of curtains in Dubai and Abu Dhabi,"

### Tab: Human (113) — nothing in the documents answers these
Format: # | Question | Asked | Tag

1 | Are the curtains being delivered today? | 1 | No tag
2 | How much for a wave pleat? | 1 | No tag
3 | Do you stock dynamic designs book 204? | 1 | No tag
4 | Is there a balance due on the second order? | 1 | No tag
5 | Do you also do curtain cleaning? | 1 | No tag
6 | What is your email address? | 1 | No tag
7 | Can you provide a photo of the curtains? | 2 | No tag
8 | What is FOC and BO in your pricing? | 1 | No tag
9 | Why is the updated curtain fabric not showing on your invoice? | 1 | No tag
10 | Are pelmets available, and what are the ideal size and space requirements to hide stitches and fit curtains inside? | 1 | No tag
11 | How much height do you need for installation? | 1 | No tag
12 | What is the price difference between materials (e.g., linen vs blackout)? | 1 | No tag
13 | Is my sheer curtain torn panel repairable or does it need replacing (with price estimate)? | 1 | No tag
14 | What is the price for sheer curtains in the bedroom? | 2 | No tag
15 | What is the price for a glass door curtain (90x215)? | 1 | No tag
16 | What is the price of metal hooks with the rail (or are plastic ones included)? | 1 | No tag
17 | Can you send photos or images of specific curtain styles/colors (e.g., American style, roller blind we selected)? | 1 | No tag
18 | What kind of track rails and hangers do you use? | 1 | No tag
19 | Why is there no Wi-Fi/Matter/Zigbee support in this motor? | 1 | No tag
20 | Can I get information about the smart rail system installation status? | 1 | No tag
21 | Can you provide the material specifications and safety certificates? | 1 | No tag
22 | There is no one who has solved the issue | 1 | No tag
23 | Pls arrange a call to tkae the curtain back to do it properly | 1 | No tag
24 | It's been almost 4 hours, why am I waiting so long for an answer? | 1 | No tag
25 | And what about motor installation along the raling | 1 | No tag
26 | pleas esne me thew payment link and let me know if uou can come before saturday | 1 | No tag
27 | And for the height size he told me About a technique where there will be no light because he will make straight curtains? | 1 | No tag
28 | Any time we are okay | 1 | No tag
29 | Last time I order curtain with you it was not needed | 1 | No tag
30 | Also what about the swatches ? I asked the sales I met last time for big swatches because I will change many windows, he said its possible to get 1m swatches for 70 aed | 1 | No tag
31 | I am available at 10 am | 1 | No tag
32 | Hi no I am not available at that time | 1 | No tag
33 | I need the bank account to be in the invoice as a government entity will be paying for it | 1 | No tag
34 | i think that and the length of 4.4m should be enough no? | 1 | No tag
35 | Would you have an approx price of 3m pelmet? | 1 | No tag
36 | I have reviewed the quote, but it's beyond my budget. | 1 | No tag
37 | Can you send me a data sheet for the motor? | 1 | No tag
38 | Is this rate/price per blind or for both blinds? | 1 | No tag
39 | Where is the difference between American pleat and wave? Can you share samples for both? | 1 | No tag
40 | Is it a problem to mount the track on the ceiling given only 16 mm clearance? | 1 | No tag
41 | Do you do vertical sheers? Do you have fabric over 3 m high without a horizontal seam? | 1 | No tag
42 | How far is the team away? | 1 | No tag
43 | What is the final price/quote including fixing and poles? | 1 | No tag
44 | Do you offer an uninstall service for moving? | 1 | No tag
45 | Can you confirm the address update for my booking? | 1 | No tag
46 | Do you accept product inquiries and orders from manufacturers in other countries (e.g., China)? | 1 | No tag
47 | How much overlap do the curtains have when closed in the center? | 1 | No tag
48 | Do you have velvet, satin or self-design fabrics available? | 1 | No tag
49 | Did you install the wrong curtains in the wrong rooms? / I want them reinstalled properly. | 1 | No tag
50 | What is the gap size on sides for roller blinds? | 1 | No tag
51 | Is the deep cleaning/house visit happening on Friday afternoon? | 1 | No tag
52 | How much does it cost to remove curtains per item? | 2 | No tag
53 | Is the grey curtain/fabric correct/available in other colors? | 1 | No tag
54 | Will you be on time / ensure punctuality next time? | 1 | No tag
55 | Can you give me aprox prices for this sizes with this moterzid blinds? | 1 | No tag
56 | It was delivered and installed as per my choice and its all fine however i really like the type which i got installed in the kitchen - so i would like to get another one prepared for office room - same dimensions etc but the fabric type should be the one used for kitchen. | 1 | No tag
57 | To calculate the quotation, I need details for Wave Style for all rooms (Living room 580cm, Master bedroom 360cm, Kids bedroom 280cm, Guest bedroom 282cm, all 292cm height with sheer + blackout). | 1 | No tag
58 | So it will be fixed today because they left already? | 1 | No tag
59 | Do you provide fabric allowance to increase or decrease length if needed? | 1 | No tag
60 | Can you show me a picture of the emerald fabric? | 1 | No tag
61 | How much is one of this black out blind? | 1 | No tag
62 | my issue wasn't solved yet | 1 | No tag
63 | Dear Drapewell team, I have provided ample time now in order to review and investigate this issue. And do not understand the delay | 1 | No tag
64 | Last question whats the percentage of blackout in this fabric? | 1 | No tag
65 | Is the link working? | 1 | No tag
66 | Do you have light pink fabrics? | 1 | No tag
67 | Is that with Hasan Rasheed? | 1 | No tag
68 | if i want to do a roller blind curtain without the gap i want an L angle pvc strap. | 1 | No tag
69 | What is the price for two curtain sets (sheer + blackout) for the following room dimensions? | 1 | No tag
70 | Can I get a job there as a WPC fluted wall panel installer/worker? | 1 | No tag
71 | How will the concealed rack be installed with a decorative junction between wall and ceiling? Will you remove and reinstall it? | 1 | No tag
72 | Are you the only person experiencing this issue? | 1 | No tag
73 | What is the price for sheer curtains and non-blackout curtains for a window size of 310cm length and 540cm width? | 1 | No tag
74 | Do you offer eco-friendly curtains that are formaldehyde-free and silicone-based? | 1 | No tag
75 | Do you have Ozarro tulle in Eco-Tex Standard 10 or 11? | 1 | No tag
76 | Do you have a published travel fee for Sharjah visits? | 1 | No tag
77 | What is your earliest availability? | 3 | No tag
78 | How many pleats can I choose? Can I have fewer pleats? | 1 | No tag
79 | What are the quotation prices for blackout roller blinds? | 2 | No tag
80 | What is the price regarding side channels? | 1 | No tag
81 | What is the difference in price compared to other companies offering 2-day installation? | 1 | No tag
82 | Do you make pelmets? | 1 | No tag
83 | And do you have this type of curtain rod by any chance? | 1 | No tag
84 | Can you send a copy of the valid visa if the Emirates ID has expired? | 1 | No tag
85 | Is that the whitest fabric in your catalogue? | 1 | No tag
86 | Are you sourcing decor lines from China at the moment? | 1 | No tag
87 | Is the quote link different from what the consultant gave me? | 1 | No tag
88 | Can you show me which fabric is American? | 1 | No tag
89 | Did you break a hook/rope/motor on my current blind? | 1 | No tag
90 | Is there fabric available in dark real wood color like teak? | 1 | No tag
91 | Do you have blackout curtains in this exact color and fabric? | 3 | No tag
92 | Are you kidding really? | 1 | No tag
93 | What is your WhatsApp number? | 3 | No tag
94 | Do you have any burgundy color curtains. | 1 | No tag
95 | Why didn't you let me know last week about that? | 1 | No tag
96 | What is the ETA of the team for the visit today? | 1 | No tag
97 | Will you install with the same plastic ones or better ones? | 1 | No tag
98 | What is your name and contact number? | 1 | No tag
99 | Can you provide the best prices for wooden and faux wood blinds of specific dimensions? | 1 | No tag
100 | Do you have wooden or faux wood Venetian blinds in grey available? | 1 | No tag
101 | Are you able to share with me the measurements of the windows in all the spaces that you quoted for? | 1 | No tag
102 | Can you provide the ID/trading license of the technician who will visit? | 1 | No tag
103 | Could you provide separate quotes for two options (Motorized curtains vs Motorized blinds) itemized by room and including all costs? | 1 | No tag
104 | Can you send them to villa 114? | 1 | No tag
105 | Why is the WiFi switch so expensive? | 1 | No tag
106 | What's the price difference in both options? | 3 | No tag
107 | Can you share the bank letter if available? | 1 | No tag
108 | Do you still have the measurements and choice of fabric I did a few months ago? | 1 | No tag
109 | Can you issue a separate invoice for this location with C details? | 1 | No tag
110 | What will be the total cost? | 1 | No tag
111 | When is the new payment subscription date scheduled for a fixed issue versus an unconfirmed reschedule? | 1 | No tag
112 | How often should residents replace curtains in Dubai based on fabric type? | 1 | No tag
113 | Why did the founders decide to add curtains and blinds to their product range? | 1 | No tag
