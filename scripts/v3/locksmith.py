"""Locksmith landing (/industry_locksmith), approved by Jorge on Dec 11, 2026.

Targets "AI receptionist for locksmiths". One example call only (the acted lockout call
from /hear-a-sample-call), no dispatch, booking or result claims. Prices unchanged.
Called from build.py instead of build_trade() for the locksmith entry.
"""
import json

LP = '/industry_locksmith'
START = f'/start?trade=locksmith&amp;lp={LP}'
NOTE = 'No credit card required.'
AUDIO = '/audio/sample-locksmith.mp3'

# Same dialogue as the "key" entry in js/hear-sample-config.js (acted call, simulated caller).
TRANSCRIPT = [
    ('Revo', 'Thank you for calling 10 Minute Locksmith. How can I help you?'),
    ('Caller', 'Hi, I got locked out of my house.'),
    ('Revo', 'Hey, yeah, no problem. I just want to make sure I understand. Are you needing a locksmith service today?'),
    ('Caller', 'Yes.'),
    ('Revo', 'Okay, sure. What kind of locksmith service do you need?'),
    ('Caller', 'I just need someone to help me unlock the front door. I left the keys inside.'),
    ('Revo', 'What’s the address where you need the service?'),
    ('Caller', '690 Stanford Drive, Concho, Arizona 85924.'),
    ('Revo', 'I have 690 Stanford Drive, Concho, Arizona 85924. Is that correct?'),
    ('Caller', 'Yes.'),
    ('Revo', 'Can I get your first name?'),
    ('Caller', 'Brandy.'),
    ('Revo', 'I have your first name as Brandy. Is that correct?'),
    ('Caller', 'That’s correct.'),
    ('Revo', 'Great. And what’s the best callback number for you?'),
    ('Caller', '602-635-1953.'),
    ('Revo', 'I have 602-635-1953, is that correct?'),
    ('Caller', 'Yeah.'),
    ('Revo', 'Please keep your line available, our specialist will give you a call. Thank you so much for calling.'),
    ('Caller', 'Thank you, bye.'),
]

FAQS = [
    ('What information does Revo collect on a locksmith call?',
     'In our example call, Revo asks what service the caller needs, the service address, their first name and the best callback number. '
     'It reads the address and phone number back to confirm them. You set the script, so you can adjust what Revo asks.'),
    ('What does my business receive after the call?',
     'A call summary in the Revo app with who called, their callback number, the address and what they need. On Crew and Fleet plans, the call recording is there too. '
     'You have everything you need to call back without listening to a voicemail.'),
    ('What happens after the call?',
     'Revo tells the caller to keep their line open for a call back from your team. Your team calls back, confirms the price and arrival time, '
     'and decides whether to take the job. Revo doesn’t send a tech or promise an arrival time on its own.'),
]

CALLS = [
    ('House and car lockouts', 'Revo gets the address and the situation so you know where to go and what to bring.'),
    ('Rekeys and lock changes', 'Revo takes the details so you can call back with a quote.'),
    ('Commercial jobs', 'Business name, address and what they need, in one summary.'),
    ('After-hours calls', 'Revo answers nights, weekends and holidays, 24/7.'),
]


def build(t, h):
    """t = the locksmith TRADES entry, h = the build module (helpers and page())."""
    A, e = h.A, h.e

    def btn(pos, cls='hv3-btn--primary', label='Get 10 free calls', icon='icon-send-white.svg'):
        return (f'<a class="hv3-btn {cls} hv3-btn--lg" href="{START}" data-cta="{pos}">{label} '
                f'<img src="{A}{icon}" alt=""></a>')

    others = ''.join(f'<a href="/v3/industries/{o["slug"]}">{o["name"]}</a>' for o in h.TRADES if o is not t)

    hero_inner = (f'<p class="v3-crumbs"><a href="/v3/industries">Industries</a><span>/</span><span>Locksmith</span></p>'
                  f'<p class="hv3-label hv3-label--dark">Locksmiths</p>'
                  f'<h1 class="v3-hero__title">AI Receptionist for Locksmiths</h1>'
                  f'<p class="v3-hero__sub">When you can’t pick up, Revo answers the call for your locksmith business. It asks what the caller needs, '
                  f'takes the service address, their name and a callback number, and sends you a call summary so your team can call back.</p>'
                  f'<div class="hv3-hero__ctas">{btn("hero")}'
                  f'<a class="hv3-btn hv3-btn--glass" href="#example-call">Hear a lockout call ↓</a></div>'
                  f'<p class="v3-ls-note v3-ls-note--dark">{NOTE}</p>' + h.call_now())

    lines = ''.join(f'<li class="v3-ls-line v3-ls-line--{"revo" if who == "Revo" else "caller"}"><b>{who}</b><span>{e(text)}</span></li>'
                    for who, text in TRANSCRIPT)
    steps = [
        ('The caller', '“I got locked out of my house.” The caller left the keys inside and needs someone to open the front door.', None),
        ('What Revo asks', 'Revo confirms the caller needs a locksmith, then asks for:',
         ['The service they need (here, unlocking the front door)', 'The service address, read back to confirm it',
          'Their first name, confirmed', 'The best callback number, read back to confirm it']),
        ('What you get', 'A call summary in the Revo app with who called, their callback number, the address and what they need. On Crew and Fleet, the call recording is there too.', None),
        ('Who takes the next step', 'You do. Revo tells the caller to keep their line open for a call back from your team. '
         'You confirm the price and arrival time, and you decide whether to take the job.', None),
    ]
    step_html = ''.join(
        f'<li class="v3-ls-step"><span class="hv3-step__num">{i + 1}</span><div><h3>{e(a)}</h3><p>{e(b)}</p>'
        + (('<ul>' + ''.join(f'<li>{e(x)}</li>' for x in c) + '</ul>') if c else '') + '</div></li>'
        for i, (a, b, c) in enumerate(steps))
    example = (f'<section class="v3-section" id="example-call" aria-labelledby="example-title"><div class="hv3-wrap">'
               f'<div class="v3-head"><p class="hv3-label">Example call</p>'
               f'<h2 class="v3-h2" id="example-title">A homeowner is locked out. <span class="hv3-grad-light">Here’s what happens.</span></h2></div>'
               f'<div class="v3-ls-example">'
               f'<div class="v3-ls-player"><p class="v3-ls-tag">Illustrative example. Acted call with a simulated caller.</p>'
               f'<audio controls preload="none" src="{AUDIO}">Your browser can’t play this audio.</audio>'
               f'<details class="v3-ls-transcript" open><summary>Call transcript</summary><ol>{lines}</ol></details></div>'
               f'<ol class="v3-ls-steps">{step_html}</ol></div>'
               f'<div class="v3-ls-cta">{btn("example")}<p class="v3-ls-note">{NOTE}</p></div>'
               f'</div></section>')

    how = (f'<section class="v3-section" id="how-it-works" aria-labelledby="how-title" style="padding-top:0"><div class="hv3-wrap">'
           f'<div class="v3-head"><p class="hv3-label">How it works</p><h2 class="v3-h2" id="how-title">Set up once. '
           f'<span class="hv3-grad-light">Revo picks up when you can’t.</span></h2>'
           f'<p class="hv3-lead">Most businesses are set up in about 10 minutes.</p></div><div class="v3-steps">'
           + h.steps3([('Set your script', 'Tell Revo your services, service area, hours and what counts as urgent.'),
                       ('Forward your calls', 'Keep your business number. Forward it to Revo when you’re busy, after hours or all the time.'),
                       ('Call back from the summary', 'Every call lands in the Revo app with the caller’s details and what they need.')])
           + '</div></div></section>')

    calls = ''.join(f'<div class="v3-call"><i><img src="{A}strip-icon-key.svg" alt=""></i><div><b>{e(a)}</b><span>{e(b)}</span></div></div>' for a, b in CALLS)
    calls_sec = (f'<section class="v3-section" aria-labelledby="calls-title" style="padding-top:0"><div class="hv3-wrap">'
                 f'<div class="v3-head"><p class="hv3-label">Calls Revo can take for you</p>'
                 f'<h2 class="v3-h2" id="calls-title">The calls that come in while your hands are full.</h2></div>'
                 f'<div class="v3-calls">{calls}</div></div></section>')

    pricing = h.home_section('hv3-pricing hv3-band').replace('href="/pricing"', 'href="/v3/pricing"')
    pricing = pricing.replace('Start with 10 free calls, no credit card.</div>', f'Get 10 free calls. {NOTE}</div>', 1)
    see = f'<a class="hv3-btn hv3-btn--inverse hv3-btn--lg" href="/v3/pricing">See pricing <img src="{A}icon-send-dark.svg" alt=""></a>'
    assert see in pricing, 'pricing button markup changed'
    pricing = pricing.replace(see, f'<div class="hv3-hero__ctas">{btn("pricing")}{see}</div>', 1)

    final = h.home_section('hv3-cta')
    final = final.replace('Every call answered. <span class="hv3-grad-dark">Every job on the books.</span>',
                          'Let Revo take <span class="hv3-grad-dark">the calls you can’t.</span>')
    final = final.replace('<p>Set up your app today.</p>', f'<p>Your team gets the details and makes the call back. {NOTE}</p>')
    old_btn = f'<a class="hv3-btn hv3-btn--inverse hv3-btn--lg" href="/start">Get started <img src="{A}icon-send-dark.svg" alt=""></a>'
    assert old_btn in final, 'cta button markup changed'
    final = final.replace(old_btn, btn('final', 'hv3-btn--inverse', icon='icon-send-dark.svg'))

    body = (h.hero('industries', t['photo'], hero_inner)
            + '<main>' + example + how + calls_sec + pricing
            + h.faq_block('Locksmith questions, answered.', FAQS)
            + f'<section class="v3-section--tight" aria-label="Other trades" style="padding-top:0"><div class="hv3-wrap"><div class="v3-head v3-head--center" style="margin-bottom:20px"><p class="hv3-label">Other trades</p></div>'
            f'<div class="v3-other-trades v3-more">{others}<a href="/v3/industries">All industries</a></div></div></section>'
            + final + '</main>')
    return h.page('industry_locksmith.html', 'AI Receptionist for Locksmiths | Calls Answered 24/7 | Revo',
                  'When you can’t pick up, Revo answers your locksmith calls, takes the address, name and callback number, and sends you a summary. Get 10 free calls.',
                  'industries', body, extra_head='  <link rel="stylesheet" href="/css/v3-locksmith.css">',
                  extra_scripts='<script src="/js/v3-cta.js" defer></script>\n')
