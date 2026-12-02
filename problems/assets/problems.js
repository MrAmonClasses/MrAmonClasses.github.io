/* The Problem Shelf: all content lives in this one file.
   To add a problem, copy any object in PROBLEMS, give it a new id, and set its type and strand.
   To add a new type of problem, add an entry to TYPES and make a folder for it (copy problems/fermi/). */
window.SHELF = (() => {

const CURRICULUM_URL = 'https://f10.vcaa.vic.edu.au/learning-areas/mathematics/curriculum';

/* The six strands of the Victorian Curriculum F–10 Version 2.0 Mathematics. */
const STRANDS = [
  {id:'number',      name:'Number'},
  {id:'algebra',     name:'Algebra'},
  {id:'measurement', name:'Measurement'},
  {id:'space',       name:'Space'},
  {id:'statistics',  name:'Statistics'},
  {id:'probability', name:'Probability'}
];

const TYPES = [
  {id:'fermi', name:'Fermi problems', mark:'≈', href:'fermi/',
   blurb:'Questions that look impossible until you break them into things you can estimate. The answer is an order of magnitude, and the reasoning matters more than the number.',
   start:'Getting started', extend:'Taking it further'},
  {id:'lfhc', name:'Low floor, high ceiling', mark:'⇕', href:'low-floor-high-ceiling/',
   blurb:'Tasks everyone can start in the first minute, with room for the strongest students to keep climbing. The same problem works across the whole class.',
   start:'Low floor: ways in', extend:'High ceiling: extensions'}
];

/* Content descriptions quoted from the Victorian Curriculum F–10 Version 2.0 (© VCAA, CC BY-NC).
   "…" marks a description shortened here; the full text is on the VCAA site. */
const CODES = {
  VC2M9N01:  'recognise that the real number system includes the rational numbers and the irrational numbers …',
  VC2M9P01:  'list all outcomes for two-step chance experiments both with and without replacement …',
  VC2M9P03:  'design and conduct repeated chance experiments and simulations using digital tools to estimate probabilities that cannot be determined exactly',
  VC2M10N01: 'recognise the effect of using approximations of real numbers in repeated calculations and compare the results when using exact representations',
  VC2M10A04: 'expand binomial products and factorise monic quadratic expressions using a variety of strategies',
  VC2M10A05: 'substitute values into formulas to determine an unknown and rearrange formulas to solve for a particular term',
  VC2M10A11: 'explore the connection between algebraic and graphical representations of relations such as simple quadratic, reciprocal, circle and exponential, using digital tools as appropriate',
  VC2M10A14: 'solve simple exponential equations',
  VC2M10A15: 'use mathematical modelling to solve applied problems involving inverse proportion, growth and decay, including in financial contexts to establish the compound interest formula as repeated applications of simple interest; formulate problems, choosing to apply linear, quadratic or exponential models; interpret solutions in terms of the situation; evaluate and modify models as necessary and report assumptions, methods and findings',
  VC2M10A16: 'solve equations graphically or using systematic numerical guess-check-and-refine with digital tools, with consideration of whether all solutions have been found',
  VC2M10M01: 'solve problems involving the surface area and volume of composite objects using appropriate units',
  VC2M10M04: 'use mathematical modelling to solve practical problems involving direct and inverse proportion and scaling of objects …',
  VC2M10SP02:'interpret networks and network diagrams used to represent relationships in practical situations and describe connectedness',
  VC2M10ST01:'compare data distributions for continuous numerical variables using quartiles and interquartile range and appropriate data displays including boxplots, histograms and dot plots; discuss the shapes of these distributions in terms of centre, spread, shape and outliers in the context of the data',
  VC2M10ST02:'construct scatterplots and consider a line of good fit; comment on the association between the 2 numerical variables in terms of strength, direction and linearity',
  VC2M10P02: 'describe the results of two- and three-step chance experiments, both with and without replacements, assign probabilities to outcomes and determine probabilities of events; investigate the concept of independence'
};

/* ---------- figures ---------- */
const v = (x,y) => `<circle cx="${x}" cy="${y}" r="6" fill="#2e1a2b"/>`;
const NETWORKS = `<svg viewBox="0 0 580 190" role="img" aria-label="Four networks to try, numbered 1 to 4">
<g stroke="#2e1a2b" stroke-width="3" fill="none" stroke-linecap="round">
  <path d="M20 140H100V70H20Z M20 140L100 70 M100 140L20 70 M20 70L60 25L100 70"/>
  <path d="M165 40H245V140H165Z M165 40L245 140 M245 40L165 140"/>
  <path d="M345 90L305 45V135Z M345 90L385 45V135Z"/>
  <path d="M475 90Q445 50 495 30 M475 90Q510 70 495 30 M475 90Q445 130 495 150 M475 90Q510 110 495 150 M475 90H555 M495 30L555 90L495 150"/>
</g>
<g>${v(20,140)+v(100,140)+v(20,70)+v(100,70)+v(60,25)}${v(165,40)+v(245,40)+v(165,140)+v(245,140)}${v(345,90)+v(305,45)+v(305,135)+v(385,45)+v(385,135)}${v(475,90)+v(495,30)+v(495,150)+v(555,90)}</g>
<g font-family="Nunito Sans,sans-serif" font-weight="800" font-size="16" fill="#62575e" text-anchor="middle">
  <text x="60" y="178">1</text><text x="205" y="178">2</text><text x="345" y="178">3</text><text x="515" y="178">4 (Königsberg)</text>
</g></svg>`;

const X = n => 40 + n*22;
let ticks = '';
for (let n = 0; n <= 22; n += 2) ticks += `<line x1="${X(n)}" y1="96" x2="${X(n)}" y2="102"/><text x="${X(n)}" y="120" stroke="none">${n}</text>`;
const BOXPLOT = `<svg viewBox="0 0 580 130" role="img" aria-label="Box plot: minimum 2, lower quartile 5, median 8, upper quartile 12, maximum 20">
<g stroke="#2e1a2b" stroke-width="3" fill="none">
  <line x1="${X(2)}" y1="52" x2="${X(5)}" y2="52"/><line x1="${X(12)}" y1="52" x2="${X(20)}" y2="52"/>
  <line x1="${X(2)}" y1="40" x2="${X(2)}" y2="64"/><line x1="${X(20)}" y1="40" x2="${X(20)}" y2="64"/>
  <rect x="${X(5)}" y="30" width="${X(12)-X(5)}" height="44" fill="#ffe2b0"/>
  <line x1="${X(8)}" y1="30" x2="${X(8)}" y2="74"/>
</g>
<g stroke="#62575e" stroke-width="2" fill="#62575e" font-family="Nunito Sans,sans-serif" font-size="14" font-weight="700" text-anchor="middle">
  <line x1="${X(0)}" y1="96" x2="${X(22)}" y2="96"/>${ticks}
</g></svg>`;

/* ---------- problems ---------- */
const PROBLEMS = [

/* ===== FERMI ===== */
{id:'piano-tuners', type:'fermi', strand:'number', years:[8,9,10], focus:10,
 title:'Piano tuners in Melbourne',
 question:'How many piano tuners are there in Melbourne?',
 start:[
  'What would you need to know to answer this? Make a list before you estimate anything.',
  'How many people live in Melbourne? How many households is that?',
  'What fraction of households own a piano? Don\'t forget schools, churches and music studios.',
  'How often does a piano need tuning? How many can one tuner do in a day?'],
 extend:[
  'Redo your calculation with every estimate rounded to one significant figure. How far does your answer move? Which rounding made the biggest difference?',
  'Give a low and a high value for each estimate, then work out the smallest and largest possible answers. Why is the range so wide when each estimate seems sensible?',
  'Fermi estimates often land closer than you would expect. Why might over- and under-estimates cancel out?',
  'Check your answer: search an online directory for piano tuners near you. Within a factor of 10 counts as a win.'],
 notes:`<p>Melbourne has about 5 million people. At about 2.5 people per household, that's 2 million households. If 1 in 20 has a piano, there are about 100 000 pianos, each tuned about once a year. A tuner who does 4 a day, 5 days a week, 46 weeks a year manages about 900 tunings, so Melbourne needs roughly <b>100 tuners</b>.</p>
<p>The range extension is the Year 10 Number point. Sensible low and high values for each factor give anything from about 20 to about 750 tuners, because the errors in a chain of multiplications compound.</p>`,
 codes:['VC2M10N01'],
 sources:[
  {text:'Adapted from “Piano tuners (a Fermi problem)”, Make It Count, Australian Association of Mathematics Teachers.', url:'https://makeitcount.aamt.edu.au/Maths-in-Action/Starting-points/Piano-tuners-a-Fermi-problem'},
  {text:'The original problem is attributed to Enrico Fermi, who set it for his Chicago students: “Fermi’s Piano Tuner Problem”, NASA Glenn Research Center.', url:'https://www.grc.nasa.gov/WWW/K-12/Numbers/Math/Mathematical_Thinking/fermis_piano_tuner.htm'}]},

{id:'paper-to-the-moon', type:'fermi', strand:'algebra', years:[9,10], focus:10,
 title:'Folding paper to the Moon',
 question:'How many times would you need to fold a piece of paper in half for it to be thick enough to reach the Moon?',
 start:[
  'Write a guess down first. 100 folds? 1000? A million?',
  'How thick is one sheet of paper? A ream of 500 sheets is about 5 cm thick.',
  'Make a table showing folds, number of layers and thickness. What pattern do you see?',
  'How far away is the Moon? About 384 000 km on average.'],
 extend:[
  'Write a rule for the thickness T after n folds, then solve T = the distance to the Moon. Try it graphically and by guess-check-and-refine.',
  'TED-Ed\'s version says about 45 folds and Scientific American says 42. Both are right. Which assumption explains the difference?',
  'If the paper were 10 times thicker, how many fewer folds would you need? Why is the answer always about 3, whatever thickness you start with?',
  'Each fold halves the area. If the finished stack is 1 cm by 1 cm, how much area did the paper start with? Compare that with your local council area.',
  'In 2001, student Britney Gallivan set a record by folding one long strip in half 12 times. Why is the real limit so low?'],
 notes:`<p>With paper 0.1 mm thick: T = 0.0001 × 2<sup>n</sup> m. Setting T = 384 000 000 m gives 2<sup>n</sup> ≈ 3.84 × 10<sup>12</sup>, so n ≈ 41.8 and <b>42 folds</b> is enough (about 440 000 km). TED-Ed assumes very thin paper (0.001 cm), which needs about 45 to 46 folds.</p>
<p>Every factor of 10 in thickness changes the answer by only log<sub>2</sub>10 ≈ 3.3 folds. The 1 cm² stack needed 2<sup>42</sup> cm² of paper to start with, about 440 km².</p>`,
 codes:['VC2M10A14','VC2M10A15','VC2M10A16'],
 sources:[
  {text:'Adrian Paenza, “How folding paper can get you to the moon”, TED-Ed lesson (2012).', url:'https://ed.ted.com/lessons/how-folding-paper-can-get-you-to-the-moon'},
  {text:'“How a sheet of paper can take you to the moon”, Scientific American: the 42-fold answer and Britney Gallivan’s 12-fold record.', url:'https://www.scientificamerican.com/article/how-many-paper-folds-would-get-you-to-the-moon/'}]},

{id:'fill-the-mcg', type:'fermi', strand:'measurement', years:[9,10], focus:10,
 title:'Filling the MCG',
 question:'How many tennis balls would it take to fill the MCG to the top of its stands?',
 start:[
  'What 3D shape could stand in for the MCG? A cylinder? A cylinder with a sloping ring around it?',
  'How wide is the ground? How tall are the stands? Scale from a photo using something you know, such as a cricket pitch (about 20 m long).',
  'What is the volume of one tennis ball? Its diameter is about 6.7 cm.',
  'Balls can\'t fill a space completely. What fraction of a box of tennis balls is actually ball?'],
 extend:[
  'Build a composite model: a cylinder over the ground plus a sloping ring for the stands. How much does the extra detail change your answer?',
  'Test the packing: fill a box with tennis balls or marbles, count them, and work out the fraction of space they use.',
  'How many litres of water would fill the same space? Find out Melbourne\'s daily water use and compare.',
  'A truck carries about 50 000 tennis balls. How many truckloads is that? How long would the deliveries take?'],
 notes:`<p>A simple model is a cylinder 200 m across and 40 m high: V = π × 100² × 40 ≈ 1.3 million m³. A tennis ball (radius about 3.35 cm) has a volume of about 1.6 × 10<sup>−4</sup> m³. Randomly packed balls fill about 64% of the space, so about 4000 fit in each cubic metre. That gives a total of about <b>5 billion tennis balls</b>.</p>
<p>Any answer from about 1 to 10 billion is defensible. Assess the model, the scaling and the justification, not the final number.</p>`,
 codes:['VC2M10M01','VC2M10M04'],
 sources:[
  {text:'Adapted from “How many dice would it take to fill a typical football stadium?”, from a list of Fermi problems on the Mathematical Association of America website.', url:'https://www.maa.org/node/115481'}]},

{id:'every-street', type:'fermi', strand:'space', years:[9,10], focus:10,
 title:'Every street in your suburb',
 question:'How long would it take to walk down every street in your suburb?',
 start:[
  'Roughly how big is your suburb? Use a map with a scale bar.',
  'Pick a typical block. How long are its sides? How many streets cross each kilometre of your suburb?',
  'How fast do you walk? Most people walk at about 5 km/h.',
  'Can you walk every street without walking any of them twice? Try it on a small patch of map.'],
 extend:[
  'Draw the street network for a few blocks: intersections are vertices and street sections are edges. How many edges meet at each intersection?',
  'Find the dead ends and T-intersections. Explain why an intersection with an odd number of streets forces you to double back.',
  'Is your suburb\'s network connected? What cuts it (freeways, rail lines, creeks), and where are the crossings?',
  'Real-world check: in 2018 ultrarunner Rickey Gates ran every street in San Francisco, about 2100 km in 46 days. The city covers about 47 square miles (about 122 km²). Work out the km of street per km², and compare it with your suburb.'],
 notes:`<p>In a grid of blocks 100 m by 200 m, each square kilometre holds about 1/0.1 + 1/0.2 = 15 km of street. A 4 km² suburb then has about 60 km of street. At 5 km/h that's <b>about 12 hours</b> of walking, plus extra for doubling back at dead ends and odd-degree intersections.</p>
<p>Gates's San Francisco run works out at about 17 km per km², including his doubling back. That's a useful check on the grid model.</p>`,
 codes:['VC2M10SP02'],
 sources:[
  {text:'Original problem written for this collection.'},
  {text:'Benchmark data: “This Guy Just Ran Every Single Street in San Francisco”, KQED (2018).', url:'https://kqed.org/news/11712953/this-guy-just-ran-every-single-street-in-san-francisco'},
  {text:'City area (47 square miles): GearJunkie report on the Every Single Street project.', url:'https://gearjunkie.com/news/rickey-gates-runs-every-street-san-francisco/'}]},

{id:'school-travel', type:'fermi', strand:'statistics', years:[9,10], focus:10,
 title:'How far does our school travel?',
 question:'How many kilometres do all the students at our school travel to get to and from school in a year?',
 start:[
  'You can\'t ask everyone. Who could you ask instead, and how many people?',
  'Collect each person\'s one-way distance (an online map helps) and how they usually travel.',
  'Plot your class\'s distances. What shape is the distribution? Are there outliers?',
  'To estimate a total, should you multiply by the mean or by the median? Try both.'],
 extend:[
  'Draw parallel box plots of distance for each way of travelling (car, walking, bike, public transport). Compare centre, spread, shape and outliers.',
  'Also collect travel times. Draw a scatterplot of time against distance and add a line of good fit. What does its gradient mean?',
  'Is your class a good sample of the school? Which groups might travel differently?',
  'Make the total easier to picture: how many trips around the Earth (about 40 000 km) is it?'],
 notes:`<p>Total = students × mean one-way distance × 2 trips × school days. Suppose a class's distances have a median of 4 km and a mean of 6 km (a few long trips pull the mean up). Then 1000 students over about 200 days travel 1000 × 6 × 2 × 200 ≈ <b>2.4 million km</b>, about 60 trips around the Earth.</p>
<p>Using the median gives only 1.6 million km. An estimate of a total needs the mean, so the outliers matter. That's the main statistical idea in this problem.</p>`,
 codes:['VC2M10ST01','VC2M10ST02'],
 sources:[{text:'Original problem written for this collection.'}]},

{id:'miracles', type:'fermi', strand:'probability', years:[9,10], focus:10,
 title:'A miracle a month?',
 question:'If a “miracle” is anything with a one-in-a-million chance, how often should you expect one to happen to you?',
 start:[
  'What counts as an “event”? A song coming on, a number plate, a message arriving… Roughly how many do you notice in an hour?',
  'How many hours a day are you awake and paying attention?',
  'How many days until you have seen about a million events?',
  'So is a one-in-a-million event really that rare?'],
 extend:[
  'The chance of no miracle in one event is 0.999999. Find the chance of at least one miracle in a million events. Why isn\'t it 100%?',
  'What are you assuming about the events being independent? Is that reasonable?',
  'Across the whole school, about how many one-in-a-million things happen each school day?',
  'Simulate it: use a spreadsheet\'s random numbers to run a month of events many times. How often do you see at least one miracle?'],
 notes:`<p>Littlewood's estimate: about one event per second during 8 alert hours is 28 800 events a day. A million events then take about 35 days, so roughly <b>one “miracle” a month</b>.</p>
<p>With independent events, P(at least one) = 1 − 0.999999<sup>1 000 000</sup> ≈ 1 − e<sup>−1</sup> ≈ 0.63. A school of 1000 students sees about 1000 × 28 800 × 10<sup>−6</sup> ≈ 29 “miracles” every day. With enough chances, rare events happen all the time.</p>`,
 codes:['VC2M10P02','VC2M9P03'],
 sources:[
  {text:'Based on “Littlewood’s law” (J. E. Littlewood), Wikipedia.', url:'https://en.wikipedia.org/wiki/Littlewood%27s_law'},
  {text:'A history note for the curious: the “one a month” version and the name seem to come from Freeman Dyson’s 2004 retelling. See Gwern Branwen, “Origin of ‘Littlewood’s Law of Miracles’”.', url:'https://gwern.net/littlewood-origin'}]},

/* ===== LOW FLOOR, HIGH CEILING ===== */
{id:'pi-fractions', type:'lfhc', strand:'number', years:[8,9,10], focus:10,
 title:'π as a fraction',
 question:'Find a fraction that is close to π. Now find a closer one. What is the best fraction you can find with a denominator under 10? Under 100?',
 start:[
  '3/1 is a fraction. Is it close? Can you beat it?',
  'Try each denominator in turn (4, 5, 6, 7…). For each one, which numerator gets closest to π?',
  'How will you decide which fraction is “closer”? Agree on a way to measure it.'],
 extend:[
  'Is 22/7 the best fraction with a denominator under 100? It isn\'t. Find the one that beats it.',
  'Find the best fraction with a denominator under 1000. Why is it so much better than any fraction near it?',
  'Use 3.14, 22/7 and 355/113 to work out the circumference of the Earth (radius 6371 km). How far apart are the answers?',
  'Repeated calculations: work out π<sup>10</sup> with each approximation. How does the relative error compare with the error from using it once?'],
 notes:`<p>The fractions that set a new record are 3/1, 13/4, 16/5, 19/6 and then <b>22/7</b> (error ≈ 0.0013). Nothing with a denominator up to 56 beats 22/7. Then 179/57 does, and the best fraction under 100 is <b>311/99</b> (error ≈ 0.00018). After that come 333/106 and <b>355/113</b> (error ≈ 0.00000027), and nothing beats 355/113 until 52163/16604.</p>
<p>For the Earth's circumference, 22/7 is out by about 16 km and 3.14 by about 20 km, while 355/113 is out by about 3 m. Raising an approximation to the 10th power multiplies its relative error by about 10.</p>`,
 codes:['VC2M10N01','VC2M9N01'],
 sources:[{text:'Adapted from “Approximating pi”, Illustrative Mathematics (task 2066), licensed CC BY-NC-SA 4.0.', url:'https://tasks.illustrativemathematics.org/content-standards/tasks/2066'}]},

{id:'painted-cube', type:'lfhc', strand:'algebra', years:[7,8,9,10], focus:10,
 title:'Painted cube',
 question:'A 3 × 3 × 3 cube is built from 27 small cubes, dipped in paint, then taken apart. How many small cubes have paint on 3 faces? On 2? On 1? On none? What happens with other sizes of cube?',
 start:[
  'Build a 3 × 3 × 3 cube from blocks, or sketch one. Where are the cubes with 3 painted faces?',
  'Try a 2 × 2 × 2 and a 4 × 4 × 4 cube. Record your results in a table.',
  'Which counts stay the same as the cube grows? Which ones grow?'],
 extend:[
  'Write an expression for each count for an n × n × n cube.',
  'Show by expanding that your four expressions add up to n³.',
  'Graph each count against n. Which is linear, which is quadratic and which is cubic? Why does the geometry make it so?',
  'For what size of cube do the unpainted cubes first outnumber the painted ones?',
  'What if the large shape were an a × b × c cuboid instead?'],
 notes:`<p>For n ≥ 2: <b>8</b> cubes have 3 painted faces (the corners), <b>12(n − 2)</b> have 2 (the edges), <b>6(n − 2)²</b> have 1 (the faces) and <b>(n − 2)³</b> have none (the inside).</p>
<p>Expanding (n − 2)³ + 6(n − 2)² + 12(n − 2) + 8 gives n³. It's also ((n − 2) + 2)³ written out with the binomial expansion. Unpainted cubes first outnumber painted ones when n = 10 (512 against 488).</p>`,
 codes:['VC2M10A04','VC2M10A11','VC2M10A16'],
 sources:[{text:'“Painted Cube”, NRICH, University of Cambridge.', url:'https://nrich.maths.org/2322'}]},

{id:'cuboids-100', type:'lfhc', strand:'measurement', years:[7,8,9,10], focus:10,
 title:'Cuboids with surface area 100',
 question:'Find a cuboid with whole-number edge lengths that has a surface area of exactly 100 square units. Is there more than one? Can you find them all?',
 start:[
  'Work out the surface area of a 2 × 3 × 5 cuboid. Is it too big or too small?',
  'Change one edge at a time and keep a record. Can you get within 10 of 100?',
  'Why is the surface area of a whole-number cuboid always even?'],
 extend:[
  'Write a formula for the surface area and halve it. Rearrange it to give c in terms of a and b, then search systematically, perhaps with a spreadsheet.',
  'Prove you have found them all. (If the shortest edge is 5 or more, what is the smallest possible surface area?)',
  'Which surface areas can\'t be made with any whole-number cuboid? Find them all up to 200.',
  'Of all cuboids with surface area 100, not just whole-number ones, which has the largest volume?'],
 notes:`<p>There are exactly two: <b>1 × 2 × 16</b> and <b>2 × 4 × 7</b>. From 2(ab + bc + ca) = 100 we get ab + bc + ca = 50, so c = (50 − ab)/(a + b). If the shortest edge is 5 or more, ab + bc + ca ≥ 75, so the shortest edge is at most 4 and the search ends.</p>
<p>Up to 200, the impossible surface areas are every odd number plus 2, 4, 8, 12, 20, 36, 44, 60, 84, 116, 140 and 156. The ceiling here is very high. Halved, the full list of known impossible values is 1, 2, 4, 6, 10, 18, 22, 30, 42, 58, 70, 78, 102, 130, 190, 210, 330, 462. Nobody has proved there isn't one more: that depends on the unproved Generalised Riemann Hypothesis (OEIS A025052).</p>
<p>The largest volume is the cube with edge √(50/3) ≈ 4.08, which has volume ≈ 68.0.</p>`,
 codes:['VC2M10M01','VC2M10A05'],
 sources:[
  {text:'“Cuboids”, NRICH, University of Cambridge.', url:'https://nrich.maths.org/2383'},
  {text:'For the ceiling: OEIS A025052, “Numbers not of form ab + bc + ca for 1 ≤ a ≤ b ≤ c”.', url:'https://oeis.org/A025052'}]},

{id:'traverse-it', type:'lfhc', strand:'space', years:[7,8,9,10], focus:10,
 title:'Can you traverse it?',
 question:'A network is traversable if you can draw it without lifting your pen and without going over any line twice. Which of these networks are traversable? Can you find a rule that tells you before you start?',
 figure:{svg:NETWORKS, caption:'Try each network. Network 4 is Euler’s map of the seven bridges of Königsberg.'},
 start:[
  'Try each network. Mark where you started and where you finished.',
  'Draw networks of your own: one you can do and one you can\'t.',
  'Count how many lines meet at each point (vertex) and write the number beside it.'],
 extend:[
  'What do the traversable networks have in common? What about the ones where you finish where you started?',
  'Explain why every vertex in the middle of your route must have an even number of lines.',
  'Prove that every network has an even number of odd vertices. (Hint: add up all the degrees.)',
  'For a network that isn\'t traversable, what is the fewest lines you must add to make it traversable?',
  'Use your rule to settle the Bridges of Königsberg.'],
 notes:`<p>A connected network is traversable exactly when it has <b>0 or 2 vertices of odd degree</b>. With 0, you can start anywhere and finish where you started (a circuit). With 2, you must start at one odd vertex and finish at the other.</p>
<p>A route uses 2 lines each time it passes through a vertex, which is why the vertices in the middle need even degree. The degrees add to twice the number of edges, so the number of odd vertices is always even.</p>
<p>Networks 1 and 3 are traversable and networks 2 and 4 are not. Königsberg has 4 odd vertices.</p>`,
 codes:['VC2M10SP02'],
 sources:[
  {text:'“Can You Traverse It?”, NRICH, University of Cambridge.', url:'https://nrich.maths.org/11826'},
  {text:'Follow-up: “The Bridges of Konigsberg”, NRICH.', url:'https://nrich.maths.org/2327'}]},

{id:'same-box', type:'lfhc', strand:'statistics', years:[8,9,10], focus:10,
 title:'Same box, different story',
 question:'Make a data set of 11 whole numbers that gives this box plot. Then make a second data set with exactly the same box plot that looks as different as possible.',
 figure:{svg:BOXPLOT, caption:'Minimum 2, Q1 5, median 8, Q3 12, maximum 20.'},
 start:[
  'Write 11 blanks in order. Which positions must hold the minimum, Q1, the median, Q3 and the maximum?',
  'Fill in those five, then choose the other six. Check by drawing the box plot.',
  'Draw a dot plot of each data set. Do they look alike?'],
 extend:[
  'What is the largest possible mean? The smallest?',
  'List everything about the data that the box plot fixes and everything it leaves free.',
  'With 12 values instead of 11, how much more freedom do you have? Why?',
  'Can a data set have its mean above Q3? Build one or explain why not.',
  'Look up “Same Stats, Different Graphs” from Autodesk Research. What does it say about trusting a summary over a picture?'],
 notes:`<p>Find the quartiles as the medians of the 5 values on each side of the median, which is how most CAS calculators do it. Agree on one method with the class first. The minimum, Q1, median, Q3 and maximum are then the 1st, 3rd, 6th, 9th and 11th values.</p>
<p>The other six can vary within limits: the 2nd from 2 to 5, the 4th and 5th from 5 to 8, the 7th and 8th from 8 to 12, and the 10th from 12 to 20. The mean can be anything from <b>87/11 ≈ 7.9</b> to <b>112/11 ≈ 10.2</b>.</p>
<p>The mean can sit above Q3: 0, 0, 0, 0, 0, 0, 1000 has Q3 = 0 and a mean of about 143.</p>`,
 codes:['VC2M10ST01'],
 sources:[
  {text:'Original problem written for this collection.'},
  {text:'Inspired by Justin Matejka and George Fitzmaurice (2017), “Same Stats, Different Graphs”, Autodesk Research. Fig. 7 shows three different distributions that give the same box plot.', url:'https://www.research.autodesk.com/publications/same-stats-different-graphs/'}]},

{id:'nontransitive-dice', type:'lfhc', strand:'probability', years:[8,9,10], focus:10,
 title:'Non-transitive dice',
 question:'Red has faces 1, 1, 6, 6, 8, 8. Green has 2, 2, 4, 4, 9, 9. Blue has 3, 3, 5, 5, 7, 7. You and a friend each pick a different die and roll it, and the higher number wins. Your friend offers to let you choose first. Should you?',
 start:[
  'Play! Roll two of the dice 20 times and record who wins.',
  'Which die looks best? Work out each die\'s average roll.',
  'Draw a 6 × 6 table of outcomes for one pair of dice and count the wins.'],
 extend:[
  'Find the probability of each die beating each of the others. What is strange about the results?',
  'Explain the winning strategy. What should you do if your friend chooses first?',
  'Now each player rolls two of their chosen dice and adds them. Does the cycle survive?',
  'Design your own set of three non-transitive dice using the numbers 1 to 9.'],
 notes:`<p>All three dice average 5, yet <b>Red beats Blue, Blue beats Green and Green beats Red</b>, each with probability 5/9. “Beats” isn't transitive here, so whoever picks second can always choose a die that beats the first. Let the other person choose first.</p>
<p>With two dice each the cycle breaks. Red beats Green 44/81 to 37/81, Red edges Blue 39/81 to 38/81 (4/81 ties), and Blue edges Green by the same margin. So with two dice, Red is the best choice.</p>`,
 codes:['VC2M10P02','VC2M9P01'],
 sources:[{text:'“Non-transitive Dice”, NRICH, University of Cambridge.', url:'https://nrich.maths.org/7541'}]}
];

return {STRANDS, TYPES, CODES, CURRICULUM_URL, PROBLEMS};
})();
