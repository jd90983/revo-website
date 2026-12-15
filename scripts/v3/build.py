#!/usr/bin/env python3
"""Builds the Revo pages in the new branding (approved in Figma "Revo Web v3 · Para aprobación",
Dec 10, 2026) at their existing URLs, so rankings carry over:

  pricing.html (/pricing), industries.html (/industries), industry_<trade>.html (/industry_<trade>)

The old /v3/ test URLs 301 to these (vercel.json). Files live at the repo root because the
site build only publishes root HTML files.

Head tracking (opt-out guard, GTM, Meta pixel, TikTok definition) is copied from index.html, and the
shared sections (why Revo, how it works, sample call, pricing teaser, support, CTA, footer) are taken from
the live index.html, so these pages stay in step with the live home. Run:
  python3 scripts/v3/build.py
"""
import html
import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX = (ROOT / 'index.html').read_text()
HOME = INDEX  # the live, fully rendered home v3
A = '/images/home-v3/'
APP_STORE = 'https://apps.apple.com/us/app/revo-ai-receptionist/id6768915591'
PLAY = 'https://play.google.com/store/apps/details?id=com.yahlli.revoAi'
LOGIN = 'https://web.revoapp.ai/'


def between(text, start, end, include_end=True):
    i = text.index(start)
    j = text.index(end, i) + (len(end) if include_end else 0)
    return text[i:j]


def e(s):
    return html.escape(s, quote=True)


HEAD_TOP = between(INDEX, '<!-- Privacy opt-out / GPC', '<!-- End Google Tag Manager -->')
META_PIXEL = between(INDEX, '<!-- Meta Pixel Code -->', '<!-- End Meta Pixel Code -->')
TIKTOK = between(INDEX, '<!-- TikTok Pixel', '<!-- End TikTok Pixel -->')
GTM_NOSCRIPT = between(INDEX, '<noscript><iframe src="https://www.googletagmanager.com/ns.html', '</noscript>')


def home_section(cls):
    """A whole <section class="cls ..."> from the home body (sections are not nested)."""
    if f'<section class="{cls}' not in HOME:
        # Frozen copy for sections the home no longer has (the .hv3-sample player, Dec 14, 2026).
        part = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'partials', cls.split()[0] + '.html')
        return open(part).read().strip()
    i = HOME.index(f'<section class="{cls}')
    j = HOME.index('</section>', i) + len('</section>')
    # A section hidden on the home (e.g. "Hear the difference", Dec 11) stays visible on the v3 pages.
    return re.sub(r'^(<section [^>]*?) hidden>', r'\1>', HOME[i:j], count=1)


BADGES = ('<div class="hv3-badges">'
          f'<a class="hv3-badge hv3-badge--apple" href="{APP_STORE}" target="_blank" rel="noopener noreferrer" aria-label="Download on the App Store">'
          f'<img class="b1" src="{A}appstore-bg.svg" alt=""><img class="b2" src="{A}appstore-border.svg" alt="">'
          f'<img class="b3" src="{A}appstore-apple.svg" alt=""><img class="b4" src="{A}appstore-text.svg" alt=""><img class="b5" src="{A}appstore-top.svg" alt=""></a>'
          f'<a class="hv3-badge hv3-badge--google" href="{PLAY}" target="_blank" rel="noopener noreferrer" aria-label="Get it on Google Play"><img src="{A}google-play.png" alt=""></a>'
          '</div>')

TRADES = [
    dict(slug='hvac', name='HVAC', icon='flame', start='hvac', sample=None, photo='trade-hvac.webp',
         noun='HVAC company', crew='techs',
         quote='“It’s 30 degrees out and our furnace just quit.”',
         steps=['Flags a no-heat emergency', 'Collects the address', 'Books the first open slot'],
         card='No-heat and no-cool calls, tune-ups and replacement estimates.',
         calls=[('No heat, no cool', 'Flags it as urgent by your rules, gets the address and system details, and books or alerts you right away.'),
                ('Tune-ups and maintenance', 'Books seasonal maintenance visits on your calendar, inside the hours you set.'),
                ('Replacement estimates', 'Qualifies the lead: home size, system age, timing. Then books the estimate.'),
                ('Existing jobs', 'Takes reschedules and arrival-time questions so your techs aren’t stopped mid-job.')],
         faq=('Can Revo book maintenance visits and tune-ups?',
              'Yes. Revo books appointments on your calendar, inside the hours and service area you set, and texts the caller after the call.')),
    dict(slug='plumbing', name='Plumbing', icon='droplet', start='plumbing', sample='wrench', photo='trade-plumbing.webp',
         noun='plumbing company', crew='plumbers',
         quote='“There’s water coming through the kitchen ceiling.”',
         steps=['Treats it as an active leak', 'Gets the address', 'Sends it to your on-call plumber'],
         card='Active leaks, clogs, water heaters and remodel estimates.',
         calls=[('Active leaks and burst pipes', 'Treats it as urgent by your rules, gets the address and sends it to your on-call plumber.'),
                ('Clogs and water heaters', 'Asks the right questions and books the visit in the next open slot.'),
                ('Remodel and repipe estimates', 'Qualifies the job and books an on-site estimate.'),
                ('Existing jobs', 'Handles reschedules and “when will the plumber get here?” calls.')],
         faq=('What happens with a leak at 2 AM?',
              'Revo answers, treats it the way your rules say (book the first slot, text you right away or, on Crew and Fleet, transfer to your on-call plumber) and sends you the summary.')),
    dict(slug='locksmith', name='Locksmith', icon='key', start='locksmith', sample='key', photo='trade-locksmith.webp',
         noun='locksmith business', crew='techs',
         quote='“I’m locked out of my house and it’s 11 PM.”',
         steps=['Confirms the address', 'Quotes your after-hours rate', 'Dispatches the closest tech'],
         card='Lockouts, rekeys, lock changes and price questions, day and night.',
         calls=[('Lockouts', 'Confirms the address and the situation, quotes your rate and gets a tech on the way.'),
                ('Rekeys and lock changes', 'Books the job and tells the caller what to expect.'),
                ('Price questions', 'Gives the rates you set, so you don’t lose the job to the next number on the list.'),
                ('Business customers', 'Takes the details for commercial work and books the visit.')],
         faq=('Can Revo quote my prices?',
              'Yes. You set your rates and rules, including after-hours pricing, and Revo quotes them the same way every time.')),
    dict(slug='roofing', name='Roofing', icon='roof', start='roofing', sample=None, photo='trade-roofing.webp',
         noun='roofing company', crew='crews',
         quote='“A storm took some shingles off. Can someone look?”',
         steps=['Collects the address', 'Collects the damage details', 'Books an inspection'],
         card='Storm and leak calls, inspections and replacement estimates.',
         calls=[('Storm and leak damage', 'Collects the address and the damage details and books an inspection.'),
                ('Inspections', 'Books inspections on your calendar, inside your service area.'),
                ('Replacement estimates', 'Qualifies the lead: roof type, age and timing, then books the estimate.'),
                ('Insurance calls', 'Takes down the details your team needs before calling the homeowner back.')],
         faq=('Can Revo handle the rush after a storm?',
              'Yes. Revo answers 24/7, so storm days don’t turn into voicemail. Each caller gets a booked inspection or a clear next step.')),
    dict(slug='landscaping', name='Landscaping', icon='leaf', start=None, sample=None, photo='trade-landscaping.webp',
         noun='landscaping company', crew='crews',
         quote='“Can I get a quote for weekly mowing and spring cleanup?”',
         steps=['Qualifies the lead: lot size, services and timing', 'Books an on-site estimate'],
         card='Recurring service quotes, seasonal cleanups and installs.',
         calls=[('Recurring service', 'Qualifies weekly or biweekly service requests and books the estimate.'),
                ('Seasonal cleanups', 'Takes spring and fall cleanup requests and books them in.'),
                ('Design and installs', 'Collects the project details and books an on-site estimate.'),
                ('Irrigation and repairs', 'Books repair visits and passes the details to your crew.')],
         faq=('My crews are out all day. Who answers?',
              'Revo does, 24/7. Every call is answered, qualified and booked, and you get the summary in the Revo app between jobs.')),
    dict(slug='air-duct-cleaning', name='Air Duct Cleaning', icon='wind', start=None, sample=None, photo='trade-air-duct-cleaning.webp',
         noun='air duct cleaning business', crew='techs',
         quote='“How much to clean the ducts in a 3-bedroom house?”',
         steps=['Shares your price range', 'Asks about vents and pets', 'Books the visit'],
         card='Price questions, whole-home cleanings and dryer vents.',
         calls=[('Price questions', 'Shares your price range and asks about home size, vents and pets.'),
                ('Whole-home cleanings', 'Books the visit on your calendar, inside your service area.'),
                ('Dryer vent cleaning', 'Adds it to the booking or books it on its own.'),
                ('Allergy and air quality concerns', 'Takes the details and books the inspection your team offers.')],
         faq=('Can Revo share my prices on the call?',
              'Yes. You set your price ranges and Revo shares them on every call, then books the visit.')),
    dict(slug='electrical', name='Electrical', icon='bolt', start='electrical', sample=None, photo='trade-electrical.webp',
         noun='electrical contractor', crew='electricians',
         quote='“Half the outlets in my kitchen just stopped working.”',
         steps=['Asks if anything is sparking or smells burnt', 'Collects the address', 'Books the first open slot'],
         card='Power problems, panel upgrades, EV chargers and repairs.',
         calls=[('Power out or sparking', 'Asks your safety questions and handles it as urgent the way you say: book the first slot or text you right away.'),
                ('Panel upgrades and EV chargers', 'Qualifies the job: home age, panel size, timing. Then books the estimate.'),
                ('Lights, outlets and ceiling fans', 'Books the repair or install on your calendar, inside your service area.'),
                ('Existing jobs', 'Takes reschedules and arrival-time questions so your electricians stay on the job.')],
         faq=('Can Revo ask my safety questions?',
              'Yes. You set the questions, like whether anything is sparking or smells burnt, and Revo asks them on every call and follows your rules for urgent calls.')),
    dict(slug='pest-control', name='Pest Control', icon='bug', start='pest-control', sample=None, photo='trade-pest-control.webp',
         noun='pest control company', crew='techs',
         quote='“We keep seeing mice in the garage. Can someone come out?”',
         steps=['Asks what pests and where', 'Collects the address', 'Books the inspection'],
         card='One-time treatments, recurring plans and termite inspections.',
         calls=[('Rodents and insects', 'Asks what the caller is seeing and where, then books the treatment or inspection.'),
                ('Recurring service plans', 'Explains the plans and prices you set and books the first visit.'),
                ('Termite inspections', 'Collects the property details and books the inspection, including for home sales.'),
                ('Existing customers', 'Handles reschedules and re-treatment requests by your rules.')],
         faq=('Can Revo sell my recurring plans?',
              'Revo explains the plans and prices you set, answers common questions and books the first visit, so the lead doesn’t go to the next company on the list.')),
]

NIGHTS = {'electrical': [('9:30 PM', 'Half the house lost power', 'Flagged urgent and texted you'), ('11:10 PM', 'Outlet sparked when plugging in', 'Flagged urgent, sent to on-call electrician'), ('6:45 AM', 'Quote for an EV charger', 'Estimate booked Thursday'), ('7:30 AM', 'Ceiling fan install', 'Booked Saturday, 9 AM')], 'pest-control': [('8:20 PM', 'Wasp nest by the front door', 'Treatment booked tomorrow'), ('9:40 PM', 'Mice in the garage', 'Inspection booked Tuesday'), ('6:30 AM', 'Quarterly service for a new home', 'Plans explained, first visit booked'), ('7:50 AM', 'Termite inspection for a home sale', 'Inspection booked Thursday')], 'hvac': [('9:42 PM', 'AC not cooling, upstairs is 85°', 'Booked first slot tomorrow, 8 AM'), ('11:58 PM', 'No heat, elderly parent at home', 'Flagged urgent and texted you'), ('6:15 AM', 'Spring tune-up for two units', 'Booked Thursday, 10 AM'), ('7:05 AM', 'Quote to replace a 15-year-old system', 'Estimate booked Friday')], 'plumbing': [('10:20 PM', 'Water coming through the kitchen ceiling', 'Flagged urgent, sent to on-call plumber'), ('11:45 PM', 'Toilet clogged, only one bathroom', 'Booked first slot, 7 AM'), ('6:30 AM', 'Water heater making noise', 'Booked today, 1 PM'), ('7:40 AM', 'Quote to repipe an older house', 'Estimate booked Monday')], 'locksmith': [('11:02 PM', 'Locked out of the house', 'Rate quoted, tech dispatched'), ('1:30 AM', 'Key broke in the car door', 'Rate quoted, tech dispatched'), ('7:10 AM', 'Rekey after moving in', 'Booked today, 11 AM'), ('8:20 AM', 'Office needs new locks', 'Visit booked Wednesday')], 'roofing': [('9:15 PM', 'Storm took off shingles', 'Inspection booked tomorrow, 9 AM'), ('10:40 PM', 'Leak over the bedroom', 'Flagged urgent and texted you'), ('6:50 AM', 'Quote for a full replacement', 'Estimate booked Thursday'), ('7:30 AM', 'Question about an insurance claim', 'Details taken, summary sent to you')], 'landscaping': [('8:30 PM', 'Weekly mowing for a corner lot', 'Lead qualified, estimate booked'), ('9:45 PM', 'Spring cleanup before a party', 'Booked Saturday morning'), ('6:40 AM', 'Sprinkler head broken', 'Repair visit booked today'), ('7:15 AM', 'Backyard redesign', 'On-site estimate booked Friday')], 'air-duct-cleaning': [('8:10 PM', 'Price for a 3-bedroom house', 'Price range shared, visit booked'), ('9:55 PM', 'Dryer takes two cycles to dry', 'Dryer vent cleaning booked'), ('6:45 AM', 'Allergies, new baby at home', 'Inspection booked Tuesday'), ('7:25 AM', 'Moving in, wants ducts cleaned first', 'Visit booked before move-in')]}

DEMO_TEL = '+16195540987'
DEMO_TEL_TXT = '(619) 554-0987'

MORE_INDUSTRIES = [  # existing industry pages for other home-service trades
    ('Garage Door', 'industry_garage_door'),
    ('Pressure Washing', 'industry_pressure_washing'), ('Painting', 'industry_painting'), ('Handyman', 'industry_handyman'),
    ('Appliance Repair', 'industry_appliance_repair'), ('Chimney Sweep', 'industry_chimney_sweep'), ('Lawn Care', 'industry_lawn_care'),
    ('Pool Services', 'industry_pool_services'), ('Restoration', 'industry_restoration'), ('Junk Removal', 'industry_junk_removal'),
    ('Carpet Cleaning', 'industry_carpet_cleaning'), ('Maid & Cleaning', 'industry_maid_cleaning'), ('Window Cleaning', 'industry_window_cleaning'),
    ('Moving', 'industry_moving'), ('Towing', 'industry_towing'), ('Snow Removal', 'industry_snow_removal'),
    ('Solar Installation', 'industry_solar_installation'), ('Alarm & Security', 'industry_alarm_security'), ('General Contracting', 'industry_general_contracting'),
    ('Construction', 'industry_construction'), ('Property Maintenance', 'industry_property_maintenance'), ('Tile', 'industry_tilling'),
]


def an(word):
    return ('an ' if word[0] in 'AEIOUaeiou' or word.startswith('HVAC') else 'a ') + word


def start_url(t=None):
    return f'/start?trade={t}' if t else '/start'


def nav(active):
    def link(label, href, key, extra=''):
        cls = ' class="is-active"' if key == active else ''
        return f'<a{cls} href="{href}">{label}{extra}</a>'
    return (f'<nav class="hv3-nav" aria-label="Main"><div class="hv3-nav__left">'
            f'<a class="hv3-nav__logo" href="/" aria-label="Revo home"><img src="{A}hero-revo-logo.svg" alt="Revo"></a>'
            f'<div class="hv3-nav__links">{link("Product", "/", "product")}{link("How it works", "/#how-it-works", "how")}'
            f'{link("Industries", "/v3/industries", "industries", f" <img src={chr(34)}{A}hero-frame.svg{chr(34)} alt={chr(34)}{chr(34)}>")}'
            f'{link("Pricing", "/v3/pricing", "pricing")}</div></div>'
            f'<div class="hv3-nav__right"><a class="hv3-nav__login" href="{LOGIN}">Log in</a>'
            f'<a class="hv3-btn hv3-btn--primary hv3-btn--md" href="/start">Get started</a>'
            f'<button class="v3-menu-btn" type="button" aria-expanded="false" aria-controls="v3-menu" aria-label="Open menu"><span></span><span></span><span></span></button></div>'
            f'<div class="v3-menu" id="v3-menu" hidden><a href="/">Product</a><a href="/#how-it-works">How it works</a>'
            f'<a href="/v3/industries">Industries</a><a href="/v3/pricing">Pricing</a><a href="{LOGIN}">Log in</a>'
            f'<a class="hv3-btn hv3-btn--primary hv3-btn--md" href="/start">Get started</a></div></nav>')


def hero(active, bg, inner, center=False):
    return (f'<header class="v3-hero"><div class="v3-hero__card"><div class="v3-hero__bg" aria-hidden="true"><img src="{A}{bg}" alt="" fetchpriority="high"></div>'
            f'<div class="v3-hero__inner">{nav(active)}<div class="v3-hero__copy{" v3-hero__copy--center" if center else ""}">{inner}</div></div></div></header>')


def call_now():
    return (f'<p class="v3-callnow"><img src="{A}support-icon-phone.svg" alt="">Hear it live: call Revo at '
            f'<a href="tel:{DEMO_TEL}">{DEMO_TEL_TXT}</a></p>')


VS_ROWS = [
    ('Answers nights, weekends and holidays', 'Yes, 24/7', 'Takes a message', 'Often extra after hours'),
    ('Books the job on your calendar', 'Yes', 'No', 'Usually takes a message'),
    ('Knows home-service calls', 'Trained on 20M+ real calls', 'No', 'Depends on the operator'),
    ('Follows your script, hours and rules', 'Yes, you set them', 'No', 'Script set by the service'),
    ('Texts the caller after the call', 'Yes', 'No', 'Varies'),
]


def vs_block(title='Revo vs. voicemail vs. a live answering service', lead=''):
    rows = ''.join(f'<tr><td>{e(a)}</td><td class="col-pop"><span class="v3-yes" aria-hidden="true"></span>{e(b)}</td>'
                   f'<td><span class="v3-no" aria-hidden="true"></span>{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in VS_ROWS)
    return (f'<section class="v3-section" aria-labelledby="vs-title"><div class="hv3-wrap"><div class="v3-head"><p class="hv3-label">Compare</p>'
            f'<h2 class="v3-h2" id="vs-title">{title}</h2>{f"<p class={chr(34)}hv3-lead{chr(34)}>{lead}</p>" if lead else ""}</div>'
            f'<div class="v3-table-wrap"><table class="v3-table v3-vs"><thead><tr><th></th><th>Revo</th><th>Voicemail</th><th>Live answering service</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div></div></section>')


def night_block(t):
    items = ''.join(f'<li><time>{e(a)}</time><div><b>{e(b)}</b><span>{e(c)}</span></div></li>' for a, b, c in NIGHTS[t['slug']])
    return (f'<section class="v3-section v3-night-wrap" aria-labelledby="night-title"><div class="hv3-wrap"><div class="v3-night">'
            f'<div class="v3-head" style="margin:0"><p class="hv3-label hv3-label--dark">After hours</p>'
            f'<h2 class="v3-h2" id="night-title">One night of {t["name"] if t["name"] == "HVAC" else t["name"].lower()} calls, <span class="hv3-grad-dark">handled your way.</span></h2>'
            f'<p class="hv3-lead">You set the rules once: what counts as urgent, when to book and when to text you. Revo follows them on every call.</p>'
            f'<p class="v3-night__note">Example night. Your calls and rules will differ.</p></div>'
            f'<ol class="v3-night__list">{items}</ol></div></div></section>')


def hear_block(t):
    s = home_section('hv3-hear')
    s = s.replace('aria-pressed="true" data-name=', 'aria-pressed="false" data-name=')
    m = re.search(r'aria-pressed="false" data-name="' + re.escape(t['name']) + r'" data-banner="([^"]+)"', s)
    if m:
        s = s.replace(m.group(0), m.group(0).replace('aria-pressed="false"', 'aria-pressed="true"'))
    banner = m.group(1) if m else A + t['photo']
    s = s.replace(f'src="{A}hear-banner-hvac.webp" alt="" loading="lazy">', f'src="{banner}" alt="" loading="lazy">', 1)
    s = s.replace('<p class="hv3-voice__title">HVAC</p>', f'<p class="hv3-voice__title">{t["name"]}</p>', 1)
    return s


def footer():
    f = between(HOME, '<footer class="hv3-foot">', '</footer>')
    f = f.replace('{{BADGES}}', BADGES)
    for t in TRADES:
        old = {'hvac': '/industry_hvac', 'plumbing': '/industry_plumbing', 'locksmith': '/industry_locksmith', 'roofing': '/industry_roofing',
               'landscaping': '/industry_landscape', 'air-duct-cleaning': '/industry_air_duct_cleaning'}.get(t['slug'])
        if old:
            f = f.replace(f'href="{old}"', f'href="/v3/industries/{t["slug"]}"')
    f = f.replace('<a href="/v3/industries/air-duct-cleaning">Air Duct Cleaning</a>', '<a href="/v3/industries/air-duct-cleaning">Air Duct Cleaning</a><a href="/v3/industries/electrical">Electrical</a><a href="/v3/industries/pest-control">Pest Control</a>')
    f = f.replace('<a href="/industries">Industries</a>', '<a href="/v3/industries">Industries</a>')
    f = f.replace('<a href="/pricing">Pricing</a>', '<a href="/v3/pricing">Pricing</a>')
    f = f.replace('<a href="#how-it-works">How it works</a>', '<a href="/#how-it-works">How it works</a>')
    # v3 pages have no .hv3-sheet for the animated footer mark: show the wordmark statically.
    f = f.replace('<footer class="hv3-foot">', '<footer class="hv3-foot is-mark-in">', 1)
    return f


def cta(title_a='Every call answered.', title_b='Every job on the books.', sub='Start with 10 free calls. No credit card.', href='/start'):
    s = home_section('hv3-cta')
    s = s.replace('Every call answered.', title_a).replace('Every job on the books.', title_b)
    s = s.replace('<p>Set up your app today.</p>', f'<p>{e(sub)}</p>').replace('href="/start"', f'href="{href}"')
    return s


def faq_block(title, items, lead=''):
    qs = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in items)
    schema = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}, ensure_ascii=False)
    return (f'<section class="v3-section" aria-labelledby="faq-title"><div class="hv3-wrap v3-faq">'
            f'<div class="v3-head" style="margin:0"><p class="hv3-label">FAQ</p><h2 class="v3-h2" id="faq-title">{title}</h2>'
            f'{f"<p class={chr(34)}hv3-lead{chr(34)}>{lead}</p>" if lead else ""}</div>'
            f'<div class="v3-faq__list">{qs}</div></div>'
            f'<script type="application/ld+json">{schema}</script></section>')


LIVE_URL = {'hvac': '/industry_hvac', 'plumbing': '/industry_plumbing', 'locksmith': '/industry_locksmith',
            'roofing': '/industry_roofing', 'landscaping': '/industry_landscape',
            'air-duct-cleaning': '/industry_air_duct_cleaning', 'electrical': '/industry_electrical',
            'pest-control': '/industry_pest_control'}


def live_links(doc):
    for slug, url in LIVE_URL.items():
        doc = doc.replace(f'"/v3/industries/{slug}"', f'"{url}"')
    return doc.replace('"/v3/industries"', '"/industries"').replace('"/v3/pricing"', '"/pricing"')


def page(path, title, desc, active, body, needs_sample=False, robots=None, extra_head='', extra_scripts=''):
    canonical = '/' + path[:-5] if path != 'index.html' else '/'
    robots_tag = f'\n  <meta name="robots" content="{robots}">' if robots else ''
    extra_head_tag = '\n' + extra_head if extra_head else ''
    scripts = ''
    if needs_sample:
        scripts += '<script src="/js/hear-sample-config.js" defer></script>\n'
    scripts += '<script src="/js/home-v3.js" defer></script>\n'
    scripts += '<script src="/js/v3-utm.js" defer></script>\n'
    scripts += '<script src="/js/v3-nav.js" defer></script>\n'
    scripts += extra_scripts
    doc = f'''<!DOCTYPE html>
<html lang="en" data-revo-chat-theme="v3">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
{HEAD_TOP}

  <title>{e(title)}</title>
  <link rel="canonical" href="https://www.revoapp.ai{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://www.revoapp.ai{canonical}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://www.revoapp.ai/images/revo_dashboard_3D_isometric.png">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(desc)}">
  <meta name="description" content="{e(desc)}">{robots_tag}
  <link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/css/home-v3.css">
  <link rel="stylesheet" href="/css/v3-pages.css">

{META_PIXEL}

{TIKTOK}{extra_head_tag}
</head>
<body class="hv3">
<!-- Google Tag Manager (noscript) -->
{GTM_NOSCRIPT}
<!-- End Google Tag Manager (noscript) -->
{body}
{footer()}
{scripts}<!-- AGENT-26 Revo web chat (opt-in widget) -->
<script src="/js/revo-chat.js" defer></script>
</body>
</html>
'''
    doc = live_links(doc.replace('{{BADGES}}', BADGES))
    out = ROOT / path
    out.write_text(doc)
    return path


# ---------------------------------------------------------------- Pricing
PLAN_SUMMARY = {
    'Solo': '24/7 revenue agent, booking, SMS follow-up and a call dashboard.',
    'Crew': 'Everything in Solo, plus transfers, WhatsApp, field service software, recordings and onboarding.',
    'Fleet': 'Everything in Crew, plus training on your own calls, multiple locations and 24/7 support.',
}
PLANS = [
    dict(name='Solo', who='One tech', now='87.50', was='175', mins=100, pop=False,
         note='First 3 monthly payments after your 10 free calls; then $175/mo.'),
    dict(name='Crew', who='One crew', now='175', was='350', mins=200, pop=True,
         note='First 3 monthly payments after your 10 free calls; then $350/mo.'),
    dict(name='Fleet', who='Multiple crews', now='350', was='700', mins=400, pop=False,
         note='First 3 monthly payments after your 10 free calls; then $700/mo.'),
]
# feature, [solo, crew, fleet], tag (None/'New' per plan index)
FEATURES = [
    ('24/7 revenue agent', [1, 1, 1], {}),
    ('Books appointments', [1, 1, 1], {}),
    ('Your own script, hours and rules', [1, 1, 1], {}),
    ('SMS follow-up', [1, 1, 1], {}),
    ('Call dashboard with summaries', [1, 1, 1], {}),
    ('Calls under 20 seconds are free', [1, 1, 1], {}),
    ('No hidden fees', [1, 1, 1], {}),
    ('Transfers calls to your team', [0, 1, 1], {1: 'New'}),
    ('WhatsApp follow-up', [0, 1, 1], {}),
    ('Connects to your field service software', [0, 1, 1], {}),
    ('Call recordings and transcripts', [0, 1, 1], {}),
    ('Dedicated onboarding', [0, 1, 1], {}),
    ('Trained on your own calls', [0, 0, 1], {2: 'New'}),
    ('Multiple numbers and locations', [0, 0, 1], {}),
    ('24/7 support + account manager', [0, 0, 1], {}),
]


def plan_card(i, p):
    feats = ''
    for f, has, tags in FEATURES:
        tag = f'<em>{tags[i]}</em>' if i in tags and has[i] else ''
        feats += f'<li{"" if has[i] else " class=off"}>{e(f)}{tag}</li>'
    btn = 'hv3-btn hv3-btn--primary hv3-btn--lg' if p['pop'] else 'hv3-btn hv3-btn--outline'
    return (f'<article class="v3-plan{" v3-plan--pop" if p["pop"] else ""}">'
            f'<div class="v3-plan__top"><div><h2 class="v3-plan__name">{p["name"]}</h2><p class="v3-plan__who">{p["who"]}</p></div>'
            f'{"<span class=v3-badge-pop>Most popular</span>" if p["pop"] else ""}</div>'
            f'<div><div class="v3-price"><b>${p["now"]}</b><span>/mo</span><s>${p["was"]}</s></div>'
            f'<p class="v3-price-note">{e(p["note"])}</p></div>'
            f'<div class="v3-minutes">{p["mins"]} minutes included <small>· 50% off launch</small></div>'
            f'<a class="{btn}" href="/start">Start with 10 free calls</a>'
            f'<p class="v3-plan__sum">{e(PLAN_SUMMARY[p["name"]])}</p>'
            f'<button class="v3-feats-toggle" type="button" aria-expanded="false">See all features</button>'
            f'<ul class="v3-feats">{feats}</ul></article>')


def build_pricing():
    hero_inner = (f'<p class="hv3-label hv3-label--dark">Pricing</p>'
                  f'<h1 class="v3-hero__title">Simple plans. <span class="hv3-grad-dark">Every call answered.</span></h1>'
                  f'<p class="v3-hero__sub">Start with 10 free calls, no credit card. Then pick the plan that fits your crew. Launch pricing: 50% off your first 3 monthly payments.</p>'
                  f'<div class="v3-pills">'
                  + ''.join(f'<span class="v3-pill"><i><img src="{A}pricing-icon-check1.svg" alt=""></i>{t}</span>'
                            for t in ['10 free calls, no credit card', 'No contract', 'Calls under 20 seconds are free', 'Set up in about 10 minutes'])
                  + '</div>')
    plans = ''.join(plan_card(i, p) for i, p in enumerate(PLANS))
    assure = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in [
        ('No contract', 'Stay because it books you jobs, not because a contract says so.'),
        ('Try it on real calls', '10 free calls before you pay anything. No credit card required.'),
        ('Keep your number', 'Forward your business line to Revo when you’re busy, after hours or all the time.'),
        ('Change plans anytime', 'Move between Solo, Crew and Fleet as your call volume grows.')])
    steps = ''.join(f'<div class="v3-step"><span class="hv3-step__num">{n}</span><h3>{t}</h3><p>{d}</p></div>' for n, t, d in [
        (1, 'Create your account', 'Tell Revo your services, service area, hours and rules. Most businesses are set up in about 10 minutes.'),
        (2, 'Forward your calls', 'Keep your business number. Revo answers your next 10 calls free.'),
        (3, 'Pick your plan', 'Like what you hear? Choose Solo, Crew or Fleet at 50% off for your first 3 monthly payments.')])
    rows = ''
    groups = {0: 'Every plan', 7: 'Crew and Fleet', 12: 'Fleet'}
    for idx, (f, has, tags) in enumerate(FEATURES):
        if idx in groups:
            rows += f'<tr class="v3-group"><td colspan="4">{groups[idx]}</td></tr>'
        cells = ''.join(f'<td{" class=col-pop" if i == 1 else ""}>{"<span class=v3-yes aria-label=Included></span>" if h else "<span class=v3-no aria-label=Not included></span>"}</td>'
                        for i, h in enumerate(has))
        rows += f'<tr><td>{e(f)}</td>{cells}</tr>'
    rows = (f'<tr><td>Minutes included each month</td><td>100</td><td class="col-pop">200</td><td>400</td></tr>'
            f'<tr><td>Launch price, first 3 monthly payments</td><td>$87.50/mo</td><td class="col-pop">$175/mo</td><td>$350/mo</td></tr>'
            f'<tr><td>Regular price</td><td>$175/mo</td><td class="col-pop">$350/mo</td><td>$700/mo</td></tr>') + rows
    table = (f'<div class="v3-table-wrap"><table class="v3-table"><thead><tr><th>Compare plans</th>'
             f'<th>Solo<small>One tech</small></th><th>Crew<small>One crew</small></th><th>Fleet<small>Multiple crews</small></th></tr></thead>'
             f'<tbody>{rows}</tbody></table></div>')
    faqs = [
        ('How does the free trial work?', 'You get 10 free calls. No credit card is needed to start. Revo answers real calls from your customers so you can judge it on your own jobs.'),
        ('How does the 50% off launch pricing work?', 'Launch rates apply to your first three monthly payments after your 10 free calls: Solo at $87.50/mo, Crew at $175/mo and Fleet at $350/mo. After that, regular rates apply: Solo $175/mo, Crew $350/mo and Fleet $700/mo.'),
        ('Is there a contract?', 'No. Revo is month to month, with no contract.'),
        ('What happens if I use all my minutes?', 'Your plan includes a set number of minutes each month. If you need more, you can move to the next plan or talk with our team about adding minutes, so you never miss a call.'),
        ('Are calls under 20 seconds really free?', 'Yes. Calls under 20 seconds don’t count against your minutes, so hang-ups and wrong numbers don’t eat into your plan.'),
        ('Can I change plans later?', 'Yes. You can move between Solo, Crew and Fleet as your call volume grows.'),
        ('Do you connect to my field service software?', 'Crew and Fleet connect to your field service software so bookings and call details sync with how you already work. Solo covers answering and booking.'),
        ('Do I need a new phone number?', 'No. Keep your business number and forward calls to Revo when you’re busy, after hours or all the time.'),
    ]
    hero_inner += call_now()
    body = (hero('pricing', 'cta-cta-band.webp', hero_inner)
            + f'<main><section class="hv3-band"><div class="hv3-wrap"><div class="v3-plans">{plans}</div>'
            f'<div class="v3-assure">{assure}</div></div></section>'
            f'<section class="v3-section" aria-labelledby="start-title"><div class="hv3-wrap"><div class="v3-head v3-head--center"><p class="hv3-label">How to start</p>'
            f'<h2 class="v3-h2" id="start-title">Hear it on your own calls <span class="hv3-grad-light">before you pay.</span></h2></div>'
            f'<div class="v3-steps">{steps}</div></div></section>'
            + vs_block('Why pay for Revo instead of voicemail or a call center?', 'Voicemail loses the caller. A live answering service takes a message. Revo books the job.').replace('class="v3-section"', 'class="v3-section" style="padding-top:0"', 1)
            + f'<section class="v3-section--tight" aria-labelledby="compare-title" style="padding-top:0"><div class="hv3-wrap"><div class="v3-head"><p class="hv3-label">Compare</p>'
            f'<h2 class="v3-h2" id="compare-title">Everything in each plan.</h2></div>{table}</div></section>'
            + faq_block('Pricing questions, answered.', faqs)
            + cta('Your next call', 'could be your next job.', 'Start with 10 free calls. No credit card.')
            + '</main>')
    return page('pricing.html', 'AI Receptionist Pricing: Compare Revo Plans',
                'Revo AI answering service plans for home service businesses: Solo, Crew and Fleet. Start with 10 free calls, no credit card.',
                'pricing', body)


# ---------------------------------------------------------------- Industries hub
def build_industries():
    strip = ''.join(f'<span class="v3-pill"><i><img src="{A}strip-icon-{t["icon"]}.svg" alt=""></i>{t["name"]}</span>' for t in TRADES)
    hero_inner = (f'<p class="hv3-label hv3-label--dark">Industries</p>'
                  f'<h1 class="v3-hero__title">Built for the trades <span class="hv3-grad-dark">that can’t miss a call.</span></h1>'
                  f'<p class="v3-hero__sub">Revo knows the calls your trade gets. It asks the right questions, handles urgent calls the way you say and books the right kind of visit, 24/7.</p>'
                  f'<div class="hv3-hero__ctas"><a class="hv3-btn hv3-btn--primary hv3-btn--lg" href="/start">Get started <img src="{A}icon-send-white.svg" alt=""></a>'
                  f'<a class="hv3-btn hv3-btn--glass" href="#trades">Find your trade</a></div>' + call_now())
    cards = ''.join(
        f'<a class="v3-trade-card" href="/v3/industries/{t["slug"]}"><img src="{A}{t["photo"]}" alt="" loading="lazy">'
        f'<span class="v3-trade-card__icon"><img src="{A}strip-icon-{t["icon"]}.svg" alt=""></span>'
        f'<h3>{t["name"]}</h3><p>{e(t["card"])}</p><span class="go">{"HVAC answering service" if t["name"]=="HVAC" else "See how it works"} →</span></a>' for t in TRADES)
    more = ''.join(f'<a href="/{slug}">{e(n)}</a>' for n, slug in MORE_INDUSTRIES)
    does = ''.join(f'<div><i><img src="{A}{ic}" alt=""></i><b>{a}</b><span>{b}</span></div>' for ic, a, b in [
        ('support-icon-phone.svg', 'Answers every call', 'Day, night and weekends, in a natural voice that sounds like your front desk. Never voicemail.'),
        ('explore-grid.svg', 'Qualifies and books', 'Asks your questions, follows your rules and books the job on your calendar.'),
        ('explore-message-square.svg', 'Texts and summarizes', 'Texts the caller after the call and puts the summary in your Revo app.')])
    body = (hero('industries', 'hero-photo-blur.webp', hero_inner)
            + '<main>'
            + f'<section class="hv3-strip" aria-label="Trades"><div class="hv3-wrap"><div class="v3-pills" style="justify-content:center">'
            + strip.replace('v3-pill"', 'v3-pill" style="background:var(--panel);color:var(--heading);border-color:var(--line)"') + '</div></div></section>'
            + f'<section class="v3-section" id="trades" aria-labelledby="trades-title" style="padding-top:24px"><div class="hv3-wrap">'
            f'<div class="v3-head"><p class="hv3-label">Most requested</p><h2 class="v3-h2" id="trades-title">Pick your trade.</h2>'
            f'<p class="hv3-lead">See the calls Revo handles for your business, step by step.</p></div>'
            f'<div class="v3-trade-grid">{cards}</div></div></section>'
            + f'<section class="v3-section" aria-labelledby="does-title" style="padding-top:0"><div class="hv3-wrap"><div class="v3-head v3-head--center"><p class="hv3-label">On every call</p>'
            f'<h2 class="v3-h2" id="does-title">Your front desk, <span class="hv3-grad-light">for every trade.</span></h2></div><div class="v3-does">{does}</div></div></section>'
            + home_section('hv3-trained')
            + f'<section class="v3-section" aria-labelledby="more-title"><div class="hv3-wrap"><div class="v3-head"><p class="hv3-label">More home services</p>'
            f'<h2 class="v3-h2" id="more-title">Don’t see your trade?</h2><p class="hv3-lead">Revo works for any home service business that books jobs by phone.</p></div>'
            f'<div class="v3-more">{more}</div></div></section>'
            + home_section('hv3-pricing hv3-band').replace('href="/pricing"', 'href="/v3/pricing"')
            + cta()
            + '</main>')
    return page('industries.html', 'Industries: AI Answering Service for Home Services | Revo',
                'Revo is the AI answering service for home service businesses: HVAC, plumbing, locksmith, roofing, landscaping, air duct cleaning and more.',
                'industries', body)


# ---------------------------------------------------------------- Trade pages
def build_trade(t):
    name, slug = t['name'], t['slug']
    others = ''.join(f'<a href="/v3/industries/{o["slug"]}">{o["name"]}</a>' for o in TRADES if o is not t)
    hero_inner = (f'<p class="v3-crumbs"><a href="/v3/industries">Industries</a><span>/</span><span>{name}</span></p>'
                  f'<p class="hv3-label hv3-label--dark">AI answering service for {name}</p>'
                  f'<h1 class="v3-hero__title">Every {name} call answered. <span class="hv3-grad-dark">Every job on the books.</span></h1>'
                  f'<p class="v3-hero__sub">Revo answers your {name.lower() if name != "HVAC" else "HVAC"} calls 24/7, asks the questions your {t["crew"]} would ask and books the job, following your script, hours and rules.</p>'
                  f'<div class="hv3-hero__ctas"><a class="hv3-btn hv3-btn--primary hv3-btn--lg" href="{start_url(t["start"])}">Start with 10 free calls <img src="{A}icon-send-white.svg" alt=""></a>'
                  + (f'<a class="hv3-btn hv3-btn--glass" href="#sample">Hear a sample call</a>' if t['sample'] else f'<a class="hv3-btn hv3-btn--glass" href="/v3/pricing">See pricing</a>')
                  + '</div>' + call_now() + '<ul class="hv3-proof" aria-label="Revo at a glance"><li><b>20M+</b><span>real calls trained on</span></li>'
                  '<li><b>10 years</b><span>in home services</span></li><li><b>24/7</b><span>every call answered</span></li></ul>')
    steps = ''.join(f'<li><b>{n + 1}</b>{e(s)}</li>' for n, s in enumerate(t['steps']))
    scenario = (f'<section class="v3-section" aria-labelledby="scenario-title"><div class="hv3-wrap">'
                f'<div class="v3-head"><p class="hv3-label">A real {name} call</p><h2 class="v3-h2" id="scenario-title">It knows the calls <span class="hv3-grad-light">{an(t["noun"])} gets.</span></h2></div>'
                f'<div class="v3-scenario"><div class="hv3-showcase__photo"><img class="bg" src="{A}{t["photo"]}" alt="" loading="lazy">'
                f'<div class="hv3-callmsg"><span class="hv3-callmsg__icon"><img src="{A}trades-icon-phone.svg" alt=""></span><span class="hv3-callmsg__text">'
                f'<span class="hv3-callmsg__row"><span>Incoming call · Customer</span><span>now</span></span><span class="hv3-callmsg__quote">{e(t["quote"])}</span></span></div></div>'
                f'<div class="hv3-handles"><div class="hv3-handles__head"><span class="hv3-mark"><img src="{A}trades-ro.svg" alt=""></span>How Revo handles it</div><ol>{steps}</ol></div>'
                f'</div></div></section>')
    calls = ''.join(f'<div class="v3-call"><i><img src="{A}strip-icon-{t["icon"]}.svg" alt=""></i><div><b>{e(a)}</b><span>{e(b)}</span></div></div>' for a, b in t['calls'])
    calls_sec = (f'<section class="v3-section" aria-labelledby="calls-title" style="padding-top:0"><div class="hv3-wrap">'
                 f'<div class="v3-head"><p class="hv3-label">What it handles</p><h2 class="v3-h2" id="calls-title">The calls that keep your {t["crew"]} busy.</h2></div>'
                 f'<div class="v3-calls">{calls}</div></div></section>')
    why = home_section('hv3-why hv3-band')
    sample = ''
    if t['sample']:
        sample = home_section('hv3-sample').replace('<section class="hv3-sample"', f'<section class="hv3-sample" id="sample" data-default="{t["sample"]}" data-keep-photo', 1)
        # one sample per trade page: drop the tab rail and use the trade photo
        sample = re.sub(r'<div class="hv3-sample__tabs"[\s\S]*?</div>\s*</div>\s*<div class="hv3-sample__chat">',
                        '</div>\n        <div class="hv3-sample__chat">', sample, count=1)
        sample = sample.replace('<div class="hv3-sample__media">', '<div class="hv3-sample__media v3-sample-solo">')
        sample = sample.replace('Listen to a Real Conversation <span class="hv3-blue">Powered by Revo</span>',
                                f'Hear Revo on a <span class="hv3-blue">{name.lower()} call.</span>').replace(
            'Experience how natural and human-like Revo’s AI sounds in real home-service calls.<br>See how Revo handles tone, urgency, and customer needs with effortless, professional responses. Choose a sample to hear it in action.',
            f'Same questions your customers ask. Listen to how Revo answers, asks the right questions and books the visit.').replace(
            'sample-plumber.webp', t['photo'])
    how = home_section('hv3-how').replace('Live in an afternoon.', 'Live today.').replace('Most businesses are set up in about 30 minutes.', 'Most businesses are set up in about 10 minutes.').replace(
        'href="/start"', f'href="{start_url(t["start"])}"')
    faqs = [
        ('Can Revo tell an emergency from a routine call?', f'Yes. You decide what counts as urgent for your {t["noun"]}. Revo flags those calls and handles them the way you say: book the first open slot, text you right away or, on Crew and Fleet, transfer the call to your team.'),
        t['faq'],
        ('Do I need a new phone number?', 'No. Keep your business number and forward calls to Revo when you’re busy, after hours or all the time.'),
        ('How long does setup take?', 'About 10 minutes for most businesses. Tell Revo your services, service area, hours and rules, then forward your calls.'),
        ('What does it cost?', 'Plans start at $87.50/mo for your first 3 monthly payments, then $175/mo. You start with 10 free calls, no credit card, and there’s no contract.'),
    ]
    body = (hero('industries', t['photo'], hero_inner)
            + '<main>' + scenario + night_block(t) + calls_sec + hear_block(t) + vs_block().replace('class="v3-section"', 'class="v3-section" style="padding-top:0"', 1) + why + sample + how
            + home_section('hv3-pricing hv3-band').replace('href="/pricing"', 'href="/v3/pricing"')
            + faq_block(f'{name} questions, answered.', faqs)
            + f'<section class="v3-section--tight" aria-label="Other trades" style="padding-top:0"><div class="hv3-wrap"><div class="v3-head v3-head--center" style="margin-bottom:20px"><p class="hv3-label">Other trades</p></div>'
            f'<div class="v3-other-trades v3-more">{others}<a href="/v3/industries">All industries</a></div></div></section>'
            + cta(f'Every {name} call answered.', 'Every job on the books.', 'Start with 10 free calls. No credit card.', start_url(t['start']))
            + '</main>')
    return page(LIVE_URL[slug][1:] + '.html', f'AI Answering Service for {name} | Revo',
                f'Revo answers your {name} calls 24/7, qualifies the job and books it on your calendar. Start with 10 free calls, no credit card.',
                'industries', body, needs_sample=bool(t['sample']))


# ---------------------------------------------------------------- Sign-up flow pages (Figma block 5)
def sample_section(default='home'):
    s = home_section('hv3-sample')
    for key in ('hammer', 'shield'):  # home services only on these pages
        s = re.sub(r'\s*<button class="hv3-sample__tab"[^>]*data-key="%s"[^>]*>.*?</button>' % key, '', s, flags=re.S)
    return s.replace('<section class="hv3-sample"', f'<section class="hv3-sample" id="sample" data-default="{default}"', 1)


def steps3(items):
    return ''.join(f'<div class="v3-step"><span class="hv3-step__num">{i + 1}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>' for i, (a, b) in enumerate(items))


def build_thank_you():
    hero_inner = (f'<p class="hv3-label hv3-label--dark">Thank you</p>'
                  f'<h1 class="v3-hero__title">You’re in. <span class="hv3-grad-dark">Let’s get Revo answering your calls.</span></h1>'
                  f'<p class="v3-hero__sub">Finish setup in the Revo app: pick your Revo number, set your greeting and rules, then forward your calls. Most businesses are set up in about 10 minutes.</p>'
                  f'<div class="hv3-hero__ctas"><a class="hv3-btn hv3-btn--primary hv3-btn--lg" href="{LOGIN}">Continue on the web <img src="{A}icon-send-white.svg" alt=""></a></div>'
                  f'<div style="margin-top:20px">{BADGES}</div>')
    body = (hero('', 'cta-cta-band.webp', hero_inner) + '<main>'
            + f'<section class="v3-section" aria-labelledby="next-title"><div class="hv3-wrap"><div class="v3-head"><p class="hv3-label">What happens next</p>'
            f'<h2 class="v3-h2" id="next-title">Three steps to <span class="hv3-grad-light">your first answered call.</span></h2></div>'
            f'<div class="v3-steps">' + steps3([('Pick your Revo number', 'Choose the number Revo answers on. Keep your business number and forward to it.'),
                                               ('Set your script and rules', 'Services, service area, hours and what counts as urgent.'),
                                               ('Forward your calls', 'Revo answers your next 10 calls free.')]) + '</div>'
            f'<div class="v3-help"><b>Questions about setup? Call support: <a href="tel:+18445231919">(844) 523-1919</a></b>'
            f'<a class="hv3-btn hv3-btn--outline" href="tel:+18445231919">Call support</a></div></div></section></main>')
    return page('thank-you.html', 'Thank You | Revo', 'You’re in. Finish setting up Revo in the app: pick your Revo number, set your rules and forward your calls.',
                '', body, robots='noindex', extra_head="<script>if (window.fbq) fbq('track', 'Lead');</script>")


def build_hear_sample():
    hero_inner = (f'<p class="hv3-label hv3-label--dark">Hear a sample call</p>'
                  f'<h1 class="v3-hero__title">Hear how Revo <span class="hv3-grad-dark">answers your customers.</span></h1>'
                  f'<p class="v3-hero__sub">Pick a sample and listen. Acted example with a simulated caller.</p>'
                  f'<div class="hv3-hero__ctas"><a class="hv3-btn hv3-btn--primary hv3-btn--lg" href="/start">Get started <img src="{A}icon-send-white.svg" alt=""></a>'
                  f'<a class="hv3-btn hv3-btn--glass" href="#sample">Listen now</a></div>' + call_now())
    body = (hero('product', 'hero-photo-blur.webp', hero_inner) + '<main>' + sample_section()
            + home_section('hv3-hear') + cta('Hear it on', 'your own calls.') + '</main>')
    return page('hear-a-sample-call.html', 'Hear a Sample Call | Revo - AI Receptionist',
                'Hear an example call with Revo’s AI receptionist: an acted scenario that shows its clarity, professionalism, and natural tone.',
                'product', body, needs_sample=True)


def build_demo():
    hero_inner = (f'<p class="hv3-label hv3-label--dark">AI receptionist · Home services</p>'
                  f'<h1 class="v3-hero__title">AI receptionist for <span class="hv3-grad-dark">home service businesses.</span></h1>'
                  f'<p class="v3-hero__sub">Revo answers customer calls while your crew is in the field. It collects the service request and job details, then sends you a clear call summary.</p>'
                  f'<div class="hv3-hero__ctas"><a class="hv3-btn hv3-btn--primary hv3-btn--lg" href="#book-demo">Book a demo ↗</a>'
                  f'<a class="hv3-btn hv3-btn--glass" href="#sample">Hear a sample ↓</a></div>')
    book = ('<section id="book-demo" class="v3-section" aria-labelledby="book-title"><div class="hv3-wrap"><div class="v3-book">'
            '<div class="v3-book__copy"><p class="hv3-label hv3-label--dark">Let’s talk about your calls</p>'
            '<h2 class="v3-h2" id="book-title">See where Revo <span class="hv3-grad-dark">fits your home service business.</span></h2>'
            '<p>Book a 10-minute session with Jorge. Discuss your trade, service requests and how your crew handles calls on-site or after hours.</p>'
            '<ul><li>Your trade’s greeting and service intake needs</li><li>How your team handles the next step</li><li>The plan and setup your workflow requires</li></ul>'
            '<p class="v3-book__note">Want to review plans first? <a href="/pricing">See current pricing and terms.</a></p></div>'
            '<div class="v3-book__card"><div id="calendar-intro"><h3>Choose a time that works for you.</h3><p>Open Revo’s booking calendar to view availability and select a session.</p>'
            '<a class="hv3-btn hv3-btn--primary hv3-btn--lg" id="load-calendar" href="https://api.leadconnectorhq.com/widget/bookings/revo-free-calls-10-minutes">Open booking calendar</a>'
            '<p class="v3-book__note">The calendar is provided by LeadConnector. It loads when you choose to open it.</p></div>'
            '<div id="calendar-holder"></div>'
            '<a class="rd-calendar-fallback" href="https://api.leadconnectorhq.com/widget/bookings/revo-free-calls-10-minutes" target="_blank" rel="noopener noreferrer">Open calendar in a new tab ↗</a></div>'
            '</div></div></section>')
    how = (f'<section class="v3-section" aria-labelledby="clarity-title"><div class="hv3-wrap"><div class="v3-head"><p class="hv3-label">Less phone tag. More clarity.</p>'
           f'<h2 class="v3-h2" id="clarity-title">A useful conversation. <span class="hv3-grad-light">A clearer next step.</span></h2></div><div class="v3-steps">'
           + steps3([('Answer with your business in mind', 'Set the greeting, intake questions, hours and handling rules your customers should hear.'),
                     ('Collect the details that matter', 'Capture the service request and callback details while your team is on-site.'),
                     ('Make follow-up easier', 'Review the call summary and next steps. Appointment booking and team transfers depend on your plan and configuration.')])
           + '</div></div></section>')
    faqs = [('What does an AI receptionist do?', 'Revo answers calls and collects customer requests using your script, hours and rules. Call summaries help your team review the request and plan follow-up.'),
            ('Will it work for my home service business?', 'Start with the questions and next steps your business needs. Use the demo to confirm the supported setup for your trade.')]
    body = (hero('product', 'trade-hvac.webp', hero_inner) + '<main>' + how + sample_section() + book
            + faq_block('A few things to know.', faqs) + '</main>')
    return page('ai-receptionist-demo.html', 'AI Receptionist for Home Service Businesses | Book a Revo Demo',
                'Revo answers calls for home service businesses while crews focus on the job. Capture service requests and job details. Book a demo.',
                'product', body, needs_sample=True, robots='noindex, follow', extra_scripts='<script src="/js/revo-demo.js" defer></script>\n')


if __name__ == '__main__':
    import sys
    sys.path.insert(0, str(Path(__file__).parent))
    from trades_more import MORE
    import locksmith
    import hvac
    for t in MORE:
        LIVE_URL[t['slug']] = t['live']
        NIGHTS[t['slug']] = t['night']
    made = [build_thank_you(), build_hear_sample(), build_demo(), build_pricing(), build_industries()] + [locksmith.build(t, sys.modules[__name__]) if t['slug'] == 'locksmith' else hvac.build(t, sys.modules[__name__]) if t['slug'] == 'hvac' else build_trade(t) for t in TRADES] + [build_trade(t) for t in MORE]
    for m in made:
        assert '{{' not in (ROOT / m).read_text(), m
        print('wrote', m)
