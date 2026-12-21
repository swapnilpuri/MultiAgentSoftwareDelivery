"""Chromium in-memory harness and deterministic autonomous flow checks; no external calls."""
from pathlib import Path
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
from playwright.sync_api import sync_playwright
import json, os, sys, re
ROOT=Path(__file__).resolve().parent
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args): pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(ROOT)))
Thread(target=server.serve_forever,daemon=True).start()
url=f'http://127.0.0.1:{server.server_port}/index.html'
results=[]; errors=[]
def mark(s): results.append(s);print('PASS',s,flush=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1600,'height':1000},accept_downloads=True)
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('console',lambda m: errors.append(m.text) if m.type=='error' and 'favicon' not in m.text else None)
    page.route('**/*',lambda route: route.continue_() if route.request.url.startswith('http://127.0.0.1:') or route.request.url.startswith(('data:','blob:')) else route.abort())
    def click(a): page.locator(f'button[data-ae="{a}"]').first.click(timeout=5000)
    def state(): return page.evaluate('()=>JSON.parse(JSON.stringify(aeLoad()))')
    def nav(v): click('nav:'+v)
    def shot(name):
        page.evaluate('()=>window.scrollTo(0,0)'); page.wait_for_timeout(80); page.screenshot(path=str(ROOT/'screenshots'/('FPA-'+name+'.png')),full_page=True)
    def ack(id): page.locator('#'+id).check()
    def auth():
        nav('policy');ack('ae-policy-ack');click('authorize');assert state()['envelope']
    def example():
        nav('readiness')
        if state()['example']:
            click('example');click('reset-example')
        else: click('example')
        assert state()['example']
        assert page.locator('[data-ae="approve-design"]').is_disabled()
        click('complete-checks');ack('ae-design-ack');click('approve-design');assert state()['design']
        nav('roadmap');click('manifest');assert len(state()['packages'])==7
        auth();nav('control');click('start');assert state()['run']=='Running'
    def fault(val): page.locator('#ae-fault').select_option(val);click('tick')
    def resolve(id,decision,notes='Reviewed simulated evidence and authorized in-scope decision only.'):
        nav('interventions');click('exception:'+id);page.locator('#ae-decision').select_option(label=decision);page.locator('#ae-decision-notes').fill(notes);click('decide:'+id)
    def load_harness(path='index.html', target=page, saved=None):
        html=(ROOT/path).read_text(); scripts=re.findall(r'<script(?: defer)? src="([^"]+)"></script>',html); css=re.findall(r'<link rel="stylesheet" href="([^"]+)">',html)
        html=re.sub(r'<script(?: defer)? src="[^"]+"></script>','',html);html=re.sub(r'<link rel="stylesheet" href="[^"]+">','',html)
        target.set_content(html)
        target.evaluate('''(saved)=>{for(const k of ['localStorage','sessionStorage']){let m=new Map(Object.entries(saved?.[k]||{}));Object.defineProperty(window,k,{configurable:true,value:{getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k),clear:()=>m.clear(),snapshot:()=>Object.fromEntries(m)}})}}''',saved)
        for f in css: target.add_style_tag(content=(ROOT/f).read_text())
        for f in scripts: target.add_script_tag(content=(ROOT/f).read_text())
    load_harness();page.locator('.project-tile').first.wait_for();assert not errors,errors;mark('Original Home renders with existing cards and actions')
    page.locator('[data-open-project="0"]').first.click();page.locator('.tabs').wait_for();mark('Original dashboard opens')
    # Existing studio navigation (actual old views intact)
    for i in [0,1,2,3,7,4,5,6]:
        page.evaluate('(i)=>{phaseIndex=i;view="phase";tab="Delivery Lifecycle";render()}',i)
        assert page.locator('#main').inner_text();assert not errors,errors
    mark('All eight legacy lifecycle studio routes render')
    page.evaluate('()=>{view="dashboard";tab="Overview";render()}');nav('readiness')
    assert page.locator('[data-ae="approve-design"]').is_disabled();mark('Unapproved original project cannot approve consolidated design')
    shot('01-readiness-blocked')
    example();mark('Isolated example readiness, design snapshot, manifest and explicit authorization')
    shot('02-execution-start');click('tick');assert len([x for x in state()['packages'] if x['status']=='Running'])==2;mark('Parallel dependency scheduling')
    shot('03-parallel-agents');click('pause');assert state()['run']=='Paused';assert not any(x['status']=='Running' for x in state()['packages']);click('resume');assert state()['run']=='Running';mark('Safe pause/resume with retained checkpoints')
    fault('blocking');s=state();assert any(e['blocking'] for e in s['exceptions']);assert any(w['status']=='Verified' for w in s['packages']);mark('Blocking exception does not stop unrelated branch')
    nav('interventions');shot('04-human-interventions');resolve(s['exceptions'][0]['id'],'Authorize bounded in-scope alternative');nav('control');assert state()['run']=='Running'
    fault('test');assert any(w['corrections']>0 for w in state()['packages']);mark('Routine verification failure automatically queues correction')
    fault('nonblocking');assert any(not e['blocking'] for e in state()['exceptions']);mark('Nonblocking exception recorded without stopping work')
    fault('context');s=state();w=next(w for w in s['packages'] if w['status']=='Interrupted');nav('recovery');shot('05-checkpoint-recovery');click('handoff:'+w['id']);assert 'Reconstructed agent handoff' in page.locator('#dialogTitle').inner_text();page.locator('#closeDialog').click();click('recover:'+w['id']);assert next(x for x in state()['packages'] if x['id']==w['id'])['status']!='Interrupted';mark('Context exhaustion handoff and checkpoint recovery')
    nav('control');assert state()['run']=='Running';fault('uncertain');s=state();w=next(w for w in s['packages'] if w['status']=='Uncertain');e=next(e for e in s['exceptions'] if e['package']==w['id'] and e['classification']=='Uncertain external outcome');resolve(e['id'],'Reconcile: not applied');nav('control');assert state()['run']=='Running';mark('Uncertain result reconciled before retry')
    click('run-to-gate');s=state();assert s['run']=='Completed',s['run'];assert all(w['status']=='Verified' for w in s['packages']);mark('Run-to-gate completes all eligible packages without repeated approval')
    nav('acceptance');assert page.locator('[data-ae="accept"]').is_disabled();page.locator('#ae-review-notes').fill('Independent simulated source and integrated evidence review; no live Git operation.');click('review-pass');ack('ae-accept-ack');page.locator('#ae-accept-notes').fill('Accepted simulated demonstration with nonblocking issue carried forward.');click('accept');ack('ae-merge-ack');click('merge');s=state();assert s['merge']['manualOnly'] and not s['merge']['merged'] and not s['merge']['deployed'];mark('Independent review, owner acceptance, exact-reference manual merge authorization')
    shot('06-product-acceptance');
    with page.expect_download() as dl: click('export')
    download=dl.value;data=json.loads(Path(download.path()).read_text());assert data['executionAuthority']['id'] and data['merge']['manualOnly'];mark('Consolidated JSON handoff downloads with evidence and authority')
    # Design impact retains upstream completed work.
    nav('change');page.locator('#ae-change-category').select_option(label='Wireframes');page.locator('#ae-change-desc').fill('Revise the UI flow without expanding authorized scope.');page.locator('[data-ae-impact="WP-005"]').check();click('analyze-change');shot('07-change-impact');page.locator('#ae-change-note').fill('Approved design update, preserve unrelated evidence.');click('approve-change');s=state();assert next(w for w in s['packages'] if w['id']=='WP-001')['status']=='Verified';assert next(w for w in s['packages'] if w['id']=='WP-005')['status']=='Pending';assert page.evaluate('()=>!aeEnvelopeCurrent(aeLoad())');mark('Material change invalidates affected and dependent work, preserves unaffected verified work')
    # Reload durability and project isolation
    before=state();page.evaluate('()=>{delete aeCache[aeKey()];render()}');assert state()['changes']==before['changes'];assert state()['checkpoints']==before['checkpoints'];mark('In-memory storage rehydration restores saved state')
    page.locator('#project').select_option('1');nav('readiness');assert not state()['example'] and not state()['design'];mark('Different project has independent state')
    page.locator('#project').select_option('0');nav('readiness');example();nav('recovery');click('restart');click('confirm-restart');assert state()['run']=='Waiting';assert any(w['status']=='Interrupted' for w in state()['packages']);mark('Simulated process restart reconstructs persisted state')
    # Fresh guided and batch mode gates
    nav('readiness');click('example');click('reset-example');click('complete-checks');ack('ae-design-ack');click('approve-design');nav('roadmap');click('manifest');nav('policy');page.locator('[data-ae-mode][value="Guided Delivery"]').check();page.locator('[data-ae-scope="WP-001"]').check();ack('ae-policy-ack');click('authorize');nav('control');click('start');click('run-to-gate');assert state()['run']=='Scope complete' and len([w for w in state()['packages'] if w['status']=='Verified'])==1;mark('Guided mode stops at authorized single package')
    nav('policy');page.locator('[data-ae-mode][value="Batched Autonomous Delivery"]').check();page.locator('[data-ae-scope="WP-002"]').check();page.locator('[data-ae-scope="WP-003"]').check();ack('ae-policy-ack');click('authorize');nav('control');click('start');click('run-to-gate');assert state()['run']=='Scope complete' and len([w for w in state()['packages'] if w['status']=='Verified'])==3;mark('Batched mode executes selected dependency-valid group then stops')
    nav('policy');shot('08-execution-policy');nav('roadmap');shot('09-autonomous-roadmap')
    page.locator('#ae-appearance').select_option('Dark');assert page.locator('.ae-dark').count()==1;shot('11-dark-roadmap');page.locator('#ae-appearance').select_option('Light');mark('System / Light / Dark preview is available on new workspaces')
    # Reject a blocking exception and prove retry cannot bypass it.
    nav('readiness');example();fault('blocking');s=state();eid=s['exceptions'][0]['id'];resolve(eid,'Reject');nav('control');click('retry');s=state();assert s['exceptions'][0]['status']=='Rejected';assert s['packages'][0]['status']=='Failed';assert page.evaluate('()=>aeOpenExceptions(aeLoad()).some(e=>e.status==="Rejected"&&e.blocking)');mark('Rejected blocking decision cannot be bypassed by retry')
    # Safe cancellation and resource exhaustion.
    nav('readiness');example();click('cancel');click('confirm-cancel');assert state()['run']=='Cancelled' and not any(w['status']=='Running' for w in state()['packages']);mark('Cancellation stops scheduling at a safe simulated boundary')
    nav('readiness');click('example');click('reset-example');click('complete-checks');ack('ae-design-ack');click('approve-design');nav('roadmap');click('manifest');nav('policy');page.locator('[data-ae-policy="duration"]').fill('1');page.locator('[data-ae-policy="duration"]').blur();ack('ae-policy-ack');click('authorize');nav('control');click('start');click('tick');assert state()['run']=='Paused' and 'resource limit' in state()['haltReason'];mark('Execution stops at an authorized resource boundary')
    # Independent correction within project authorization; checkpoint commits disabled require manual evidence.
    nav('readiness');click('example');click('reset-example');click('complete-checks');ack('ae-design-ack');click('approve-design');nav('roadmap');click('manifest');nav('policy');page.locator('[data-ae-policy="commits"]').uncheck();ack('ae-policy-ack');click('authorize');authid=state()['envelope']['id'];nav('control');click('start');click('run-to-gate');assert state()['run']=='Completed';assert not any(c['commit'] for c in state()['checkpoints']);nav('acceptance');page.locator('#ae-review-notes').fill('Routine finding for WP-005; automated correction allowed within approved scope.');page.locator('[data-ae-review-impact="WP-005"]').check();click('review-fail');assert state()['run']=='Running' and state()['envelope']['id']==authid;nav('control');click('run-to-gate');assert state()['run']=='Completed';mark('Independent routine finding corrected without redundant reauthorization')
    nav('acceptance');page.locator('#ae-review-notes').fill('Verified corrected exact simulated evidence.');click('review-pass');ack('ae-accept-ack');click('accept');assert page.locator('[data-ae="merge"]').is_disabled();click('manual-refs');for_inputs=page.locator('[data-ae-manual-ref]');
    for i in range(for_inputs.count()): for_inputs.nth(i).fill('manual-demo-review-'+str(i))
    ack('ae-manual-ref-ack');click('save-manual-refs');ack('ae-merge-ack');click('merge');assert state()['merge']['manualOnly'] and all(x['ref'].startswith('manual-demo-') for x in state()['merge']['refs']);mark('Checkpoint-commit policy enforced; manual reference gate works')
    page.locator('[data-global="Background Operations"]').first.click();assert page.get_by_text('background operation ledger',exact=False).count()>0;click('cross:0|recovery');assert page.get_by_role('heading',name='Recovery & Checkpoint Management').count()==1;mark('Background Operations links to project-scoped durable recovery')
    # Non-example consolidated UX approval blocks absent upstream design.
    page.locator('#project').select_option('1');page.evaluate('()=>{phaseIndex=3;view="phase";tab="Delivery Lifecycle";render()}');click('ux-bundle');assert page.locator('[data-ae="ux-bundle-approve"]').is_disabled();page.locator('#closeDialog').click();mark('Consolidated UX review is gated by real local design prerequisites')
    page.locator('#project').select_option('0');nav('readiness')
    # Responsive new views (legacy shell limits separately documented)
    page.set_viewport_size({'width':390,'height':844});nav('readiness');shot('10-mobile-readiness');assert page.locator('.ae-grid').first.is_visible();mark('Mobile viewport new readiness layout renders')
    page.set_viewport_size({'width':1600,'height':1000});
    # Standalone legacy pages load without source modifications
    for path in ['create.html','import.html','export.html','ux-preview.html']:
        standalone=browser.new_page();standalone.on('pageerror',lambda e: errors.append(str(e)));load_harness(path,standalone);assert standalone.locator('body').inner_text().strip();standalone.close();assert not errors,errors
    mark('Existing standalone create/import/export/UX preview pages load')
    browser.close()
server.shutdown()
assert not errors,errors
(ROOT/'FPA-VALIDATION.json').write_text(json.dumps({'environment':'Headless Chromium in-memory harness using exact HTML/CSS/JS, mocked browser storage; direct HTTP navigation blocked by administrator policy','checks':results,'page_errors':errors,'status':'PASS'},indent=2))
print('All',len(results),'checks passed.')
