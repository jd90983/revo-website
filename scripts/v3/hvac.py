"""HVAC landing (/industry_hvac): "HVAC answering service" copy from the Dec 14, 2026 brief,
corrected for #41 (no 14-day wording, Uleadz only as "our partner Uleadz", no Zapier/Make/n8n,
field service software on Crew and Fleet only). Prices unchanged.
Called from build.py instead of build_trade() for the hvac entry.
"""

TITLE = 'HVAC Answering Service: AI That Books Jobs 24/7 | Revo'
DESC = ('Revo is the AI HVAC answering service that picks up 24/7, flags no-heat calls and books the job '
        'on your calendar. Start with 10 free calls, no card.')
G = '/ai-answering-service/'

VS_ROWS = [
    ('Answers nights, weekends and holidays', 'Yes, 24/7', 'Takes a message', 'Often extra after hours'),
    ('Books the job on your calendar', 'Yes', 'No', 'Usually takes a message'),
    ('Knows home-service calls', 'Trained on 20M+ real calls', 'No', 'Depends on the operator'),
    ('Follows your script, hours and rules', 'Yes, you set them', 'No', 'Script set by the service'),
    ('Texts the caller after the call', 'Yes', 'No', 'Varies'),
    ('Connects to your field service software', 'On Crew and Fleet, with our partner Uleadz', 'No', 'Varies'),
    ('Pricing model', 'Flat monthly plan', 'Free', 'Usually per minute or per call'),
    ('Contract', 'None', 'None', 'Varies'),
]

CALLS = [
    ('No heat, no cool', 'Flags it as urgent by your rules, collects the address, the system type and whether anyone vulnerable is at home, then books the first slot or alerts you right away.'),
    ('Tune-ups and maintenance', 'Books seasonal maintenance visits on your calendar, inside the hours and service area you set, and texts the caller after the call.'),
    ('Replacement estimates', 'Qualifies the lead first: home size, system age and timing. Then it books the estimate, so your comfort advisor walks into a qualified appointment.'),
    ('Existing jobs', 'Takes reschedules and “when will the tech get here?” calls, so your techs aren’t stopped mid-job to answer the phone.'),
]

FAQS = [
    ('Can Revo tell an emergency from a routine call?', 'Yes. You decide what counts as urgent for your HVAC company. Revo flags those calls and handles them the way you say: book the first open slot, text you right away or, on Crew and Fleet, transfer the call to your team.'),
    ('Can Revo send emergency calls to my on-call tech?', 'On Crew and Fleet plans, yes. Revo can transfer urgent calls to the person you choose. On every plan, it can text you right away so you decide who goes out.'),
    ('Can Revo book maintenance visits and tune-ups?', 'Yes. Revo books appointments on your calendar, inside the hours and service area you set, and texts the caller after the call.'),
    ('Can I change my rules for summer and winter peaks?', 'Yes. Update your rules in the Revo app at any time. For example, book only no-heat and no-cool calls during a cold snap, then reopen tune-ups when things calm down.'),
    ('Does Revo connect to my field service software?', 'On Crew and Fleet plans, yes. Revo connects directly to our partner Uleadz: each call creates the customer, the job and the appointment, with the summary attached. The Solo plan doesn’t include field service software connections.'),
    ('Do I need a new phone number?', 'No. Keep your business number and forward calls to Revo when you’re busy, after hours or all the time.'),
    ('How long does setup take?', 'About 10 minutes for most businesses. Tell Revo your services, service area, hours and rules, then forward your calls.'),
    ('How much does an HVAC answering service cost?', 'With Revo, plans start at $87.50/month for your first 3 monthly payments, then $175/month. You start with 10 free calls, with no credit card and no contract. Live answering services usually bill per minute or per call, so compare on a full month of your real call volume.'),
]

MORE = [
    ('After-hours HVAC answering for no-heat and no-cool calls', 'hvac-after-hours-answering'),
    ('HVAC overflow answering while your office is open', 'hvac-overflow-answering'),
    ('HVAC call center alternative: when AI answering fits', 'hvac-call-center-alternative'),
    ('AI for HVAC business: where it helps and where it doesn’t', 'ai-for-hvac-business'),
    ('AI answering for HVAC and plumbing: feature comparison', 'compare/hvac-plumbing-ai-answering'),
]


def build(t, h):
    A, e = h.A, h.e
    start = h.start_url(t['start'])
    more_link = lambda label, slug: f'<p class="v3-hvac-more">More on this: <a href="{G}{slug}">{e(label)}</a></p>'

    hero_inner = (f'<p class="v3-crumbs"><a href="/v3/industries">Industries</a><span>/</span><span>HVAC</span></p>'
                  f'<p class="hv3-label hv3-label--dark">AI answering service for HVAC</p>'
                  f'<h1 class="v3-hero__title">HVAC Answering Service: <span class="hv3-grad-dark">Every Call Answered, Every Job Booked</span></h1>'
                  f'<p class="v3-hero__sub">Revo is an HVAC answering service that picks up 24/7, asks the questions your techs would ask and books the job on your calendar, following your script, hours and rules.</p>'
                  f'<div class="hv3-hero__ctas"><a class="hv3-btn hv3-btn--primary hv3-btn--lg" href="{start}">Start with 10 free calls <img src="{A}icon-send-white.svg" alt=""></a>'
                  f'<a class="hv3-btn hv3-btn--glass" href="/v3/pricing">See pricing</a></div>' + h.call_now()
                  + '<ul class="hv3-proof" aria-label="Revo at a glance"><li><b>20M+</b><span>real calls trained on</span></li>'
                  '<li><b>10 years</b><span>in home services</span></li><li><b>24/7</b><span>every call answered</span></li></ul>')

    steps = ''.join(f'<li><b>{n + 1}</b>{e(s)}</li>' for n, s in enumerate(t['steps']))
    scenario = (f'<section class="v3-section" aria-labelledby="scenario-title"><div class="hv3-wrap">'
                f'<div class="v3-head"><p class="hv3-label">Example HVAC call</p><h2 class="v3-h2" id="scenario-title">It knows the calls <span class="hv3-grad-light">an HVAC company gets.</span></h2></div>'
                f'<div class="v3-scenario"><div class="hv3-showcase__photo"><img class="bg" src="{A}{t["photo"]}" alt="" loading="lazy">'
                f'<div class="hv3-callmsg"><span class="hv3-callmsg__icon"><img src="{A}trades-icon-phone.svg" alt=""></span><span class="hv3-callmsg__text">'
                f'<span class="hv3-callmsg__row"><span>Incoming call · Customer</span><span>now</span></span><span class="hv3-callmsg__quote">{e(t["quote"])}</span></span></div></div>'
                f'<div class="hv3-handles"><div class="hv3-handles__head"><span class="hv3-mark"><img src="{A}trades-ro.svg" alt=""></span>How Revo handles it</div><ol>{steps}</ol></div>'
                f'</div></div></section>')

    night = h.night_block(t)
    night = night.replace('One night of HVAC calls, <span class="hv3-grad-dark">handled your way.</span>',
                          'After-hours HVAC answering, <span class="hv3-grad-dark">handled your way.</span>')
    night = night.replace('Revo follows them on every call.</p>',
                          'Revo follows them on every call, at 9 p.m. on a Tuesday or 2 a.m. on a holiday weekend.</p>'
                          '<p class="hv3-lead">Most HVAC calls that come in after hours fall into three groups. Some are true emergencies: no heat in a freezing house, no cooling with someone vulnerable at home. '
                          'Some are urgent but can wait for the first slot in the morning. The rest are routine requests that simply arrived after the office closed. '
                          'Revo sorts each call into the group you defined and takes the next step you chose for it. You only wake up for the calls you said should wake you up.</p>'
                          + f'<p class="v3-hvac-more v3-hvac-more--dark">More on this: <a href="{G}hvac-after-hours-answering">after-hours HVAC answering</a></p>', 1)

    peak = (f'<section class="v3-section" aria-labelledby="peak-title"><div class="hv3-wrap v3-hvac-text">'
            f'<div class="v3-head"><p class="hv3-label">Peak season</p><h2 class="v3-h2" id="peak-title">When every customer <span class="hv3-grad-light">calls at once.</span></h2></div>'
            f'<p>The first heat wave of summer and the first hard freeze of winter look the same from the office: every tech is on a job, the phone keeps ringing and the calls you can’t get to turn into jobs for someone else.</p>'
            f'<p>That’s when an HVAC answering service earns its keep. Revo picks up the calls your team can’t reach, during business hours as well as after them. It takes the address, the system type and what’s wrong, then books the job into an open slot or flags it for you.</p>'
            f'<p>You can also change the rules for the season. In July you might book only no-cool calls and maintenance-plan customers, and push routine estimates to the following week. In the off-season you might open the calendar back up for tune-ups. You update the rules once in the Revo app, and every call follows them from then on.</p>'
            + more_link('HVAC overflow answering', 'hvac-overflow-answering') + '</div></section>')

    cost = (f'<section class="v3-section" aria-labelledby="cost-title" style="padding-top:0"><div class="hv3-wrap v3-hvac-text">'
            f'<div class="v3-head"><p class="hv3-label">Missed calls</p><h2 class="v3-h2" id="cost-title">What a missed HVAC call <span class="hv3-grad-light">costs you.</span></h2></div>'
            f'<p>A homeowner with a broken system usually wants help today, not a callback tomorrow. Here’s a quick way to put a number on what missed calls cost you:</p>'
            f'<div class="v3-table-wrap"><table class="v3-table v3-hvac-cost"><thead><tr><th>Step</th><th>Your numbers</th><th>Example</th></tr></thead><tbody>'
            f'<tr><td>Calls you miss per week</td><td>___</td><td>6</td></tr>'
            f'<tr><td>Share that would have become a job</td><td>___ %</td><td>40%</td></tr>'
            f'<tr><td>Your average ticket</td><td>$___</td><td>$350</td></tr>'
            f'<tr><td><b>Revenue at risk per month</b></td><td><b>calls × share × ticket × 4.3</b></td><td><b>≈ $3,600</b></td></tr>'
            f'</tbody></table></div>'
            f'<p class="v3-hvac-note">Example numbers only. Use your own call log and average ticket.</p>'
            f'<p>Compare that with a plan that starts at $87.50/month. For the full worksheet, see <a href="{G}cost-of-missed-calls">the cost of missed calls</a>.</p>'
            f'</div></section>')

    calls = ''.join(f'<div class="v3-call"><i><img src="{A}strip-icon-flame.svg" alt=""></i><div><b>{e(a)}</b><span>{e(b)}</span></div></div>' for a, b in CALLS)
    calls_sec = (f'<section class="v3-section" aria-labelledby="calls-title" style="padding-top:0"><div class="hv3-wrap">'
                 f'<div class="v3-head"><p class="hv3-label">What it handles</p><h2 class="v3-h2" id="calls-title">The calls that keep your techs busy.</h2></div>'
                 f'<div class="v3-calls">{calls}</div></div></section>')

    rows = ''.join(f'<tr><td>{e(a)}</td><td class="col-pop"><span class="v3-yes" aria-hidden="true"></span>{e(b)}</td>'
                   f'<td><span class="v3-no" aria-hidden="true"></span>{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in VS_ROWS)
    vs = (f'<section class="v3-section" aria-labelledby="vs-title" style="padding-top:0"><div class="hv3-wrap"><div class="v3-head"><p class="hv3-label">Compare</p>'
          f'<h2 class="v3-h2" id="vs-title">Revo vs. voicemail vs. a live answering service</h2></div>'
          f'<div class="v3-table-wrap"><table class="v3-table v3-vs"><thead><tr><th></th><th>Revo</th><th>Voicemail</th><th>Live answering service / HVAC call center</th></tr></thead>'
          f'<tbody>{rows}</tbody></table></div>'
          f'<div class="v3-hvac-text v3-hvac-fit"><p><b>When a live answering service still makes sense.</b> If you want a person on the phone to negotiate price, talk a customer through a complicated warranty claim or handle a high volume of commercial accounts with custom terms, a staffed call center can be the better fit. '
          f'Many HVAC companies use Revo for the bulk of calls and keep people for those few exceptions. See <a href="{G}hvac-call-center-alternative">when an HVAC call center alternative fits</a>.</p></div>'
          f'</div></section>')

    why = h.home_section('hv3-why hv3-band').replace(
        'Your script, your hours, your rules. Revo book',
        'Your script, your hours, your rules. As an AI receptionist for HVAC companies, Revo book', 1)
    software = (f'<section class="v3-section" aria-labelledby="fsm-title"><div class="hv3-wrap v3-hvac-text v3-hvac-fsm">'
                f'<div class="v3-head"><p class="hv3-label">Works with your HVAC software</p><h2 class="v3-h2" id="fsm-title">Every call lands in your <span class="hv3-grad-light">field service software.</span></h2></div>'
                f'<p>On Crew and Fleet plans, Revo connects directly to our partner <a href="https://www.uleadz.com/">Uleadz</a>, field service software for home service businesses. '
                f'Each call creates the customer, the job and the appointment, with the call summary attached. No re-typing.</p></div></section>')

    how = h.home_section('hv3-how').replace('Live in an afternoon.', 'Live today.').replace(
        'Most businesses are set up in about 30 minutes.', 'Most businesses are set up in about 10 minutes.').replace(
        'href="/start"', f'href="{start}"').replace(
        '<a class="hv3-btn hv3-btn--primary hv3-btn--lg"', '<p class="v3-hvac-note">Start with 10 free calls, no credit card.</p><a class="hv3-btn hv3-btn--primary hv3-btn--lg"', 1)

    pricing = h.home_section('hv3-pricing hv3-band').replace('href="/pricing"', 'href="/v3/pricing"')
    pricing = pricing.replace('Simple monthly plans for a solo tech, a crew or multiple locations. Launch pricing, details on the pricing page.',
                              'What an answering service for HVAC costs with Revo: one simple monthly plan, no per-minute billing and no contract. Plans for a solo tech, a crew or multiple locations.')
    see = f'<a class="hv3-btn hv3-btn--inverse hv3-btn--lg" href="/v3/pricing">See pricing <img src="{A}icon-send-dark.svg" alt=""></a>'
    assert see in pricing, 'pricing button markup changed'
    pricing = pricing.replace(see, see + f'<p class="v3-hvac-more v3-hvac-more--dark"><a href="{G}answering-service-cost">Compare answering service pricing</a></p>', 1)

    more = ''.join(f'<li><a href="{G}{slug}">{e(label)}</a></li>' for label, slug in MORE)
    more_sec = (f'<section class="v3-section--tight" aria-labelledby="more-title"><div class="hv3-wrap v3-hvac-text">'
                f'<div class="v3-head" style="margin-bottom:16px"><p class="hv3-label">Guides</p><h2 class="v3-h2" id="more-title">More on HVAC call handling</h2></div>'
                f'<ul class="v3-hvac-links">{more}</ul></div></section>')
    others = ''.join(f'<a href="/v3/industries/{o["slug"]}">{o["name"]}</a>' for o in h.TRADES if o is not t)
    sources = ('<section class="v3-section--tight" aria-label="Sources" style="padding-top:0"><div class="hv3-wrap v3-hvac-text v3-hvac-sources">'
               '<p><i>Last updated: December 2026 · Reviewed by the Revo team</i></p>'
               '<p><b>Sources and current terms:</b> plan prices and trial terms from <a href="/v3/pricing">Revo pricing</a>, checked December 2026.</p></div></section>')

    body = (h.hero('industries', t['photo'], hero_inner)
            + '<main>' + scenario + night + peak + cost + calls_sec + h.hear_block(t) + vs + why + software + how + pricing
            + h.faq_block('HVAC questions, answered.', FAQS)
            + more_sec
            + f'<section class="v3-section--tight" aria-label="Other trades" style="padding-top:0"><div class="hv3-wrap"><div class="v3-head v3-head--center" style="margin-bottom:20px"><p class="hv3-label">Other trades</p></div>'
            f'<div class="v3-other-trades v3-more">{others}<a href="/v3/industries">All industries</a></div></div></section>'
            + h.cta('Every HVAC call answered.', 'Every job on the books.', 'Start with 10 free calls. No credit card.', start)
            + sources + '</main>')
    return h.page('industry_hvac.html', TITLE, DESC, 'industries', body,
                  extra_head='  <link rel="stylesheet" href="/css/v3-hvac.css">')
