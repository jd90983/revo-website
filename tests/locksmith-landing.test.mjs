import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { safeLandingPath } from '../api/_app-flow.js';

const read = f => readFileSync(new URL('../' + f, import.meta.url), 'utf8');
const html = read('industry_locksmith.html');

test('locksmith landing: canonical, title, H1 and indexable', () => {
  assert.ok(html.includes('<link rel="canonical" href="https://www.revoapp.ai/industry_locksmith">'));
  assert.ok(html.includes('<title>AI Receptionist for Locksmiths | Calls Answered 24/7 | Revo</title>'));
  assert.match(html, /<h1 class="v3-hero__title">AI Receptionist for Locksmiths<\/h1>/);
  assert.doesNotMatch(html, /<meta name="robots"/);
  assert.equal((html.match(/<h1/g) || []).length, 1);
});

test('locksmith landing: CTAs go to /start with trade and landing path, no expiry date', () => {
  const ctas = html.match(/<a [^>]*data-cta="[a-z]+"[^>]*>Get 10 free calls/g) || [];
  assert.equal(ctas.length, 4);
  for (const c of ctas) assert.ok(c.includes('href="/start?trade=locksmith&amp;lp=/industry_locksmith"'), c);
  assert.ok(html.includes('No credit card required.'));
  assert.doesNotMatch(html, /within 14 days|14-day|expires/i);
  assert.ok(html.includes('/js/v3-cta.js'));
});

test('locksmith landing: one labeled example call, no dispatch, booking or Spanish claims', () => {
  assert.equal((html.match(/<audio /g) || []).length, 1);
  assert.ok(html.includes('src="/audio/sample-locksmith.mp3"'));
  assert.ok(html.includes('Illustrative example. Acted call with a simulated caller.'));
  for (const banned of [/dispatch/i, /tech on the way/i, /books? the job/i, /on the books/i, /booked/i, /Spanish|bilingual/i,
    /20M\+|million/i, /Ucallz|Uleadz|Teli|Group-U/i, /12,000/, /hv3-hear/, /v3-night/]) {
    assert.doesNotMatch(html.replace(/<script[\s\S]*?<\/script>/g, ''), banned, String(banned));
  }
});

test('locksmith landing: prices unchanged and three FAQs in schema', () => {
  assert.ok(html.includes('<span class="amt">$87.50</span>'));
  assert.ok(html.includes('for your first 3 months, then $175/month'));
  const faq = JSON.parse(html.match(/<script type="application\/ld\+json">(\{"@context": "https:\/\/schema.org", "@type": "FAQPage"[\s\S]*?)<\/script>/)[1]);
  assert.equal(faq.mainEntity.length, 3);
});

test('landing path keeps underscores so /industry_* pages are attributed', () => {
  assert.equal(safeLandingPath('/industry_locksmith'), '/industry_locksmith');
  assert.equal(safeLandingPath('/locksmith'), '/locksmith');
  assert.equal(safeLandingPath('https://evil.com'), '');
  assert.equal(safeLandingPath('/a b'), '');
});
