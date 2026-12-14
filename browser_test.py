"""Optional end-to-end checks using Playwright and Chromium."""
import json
import os
from pathlib import Path
from playwright.sync_api import sync_playwright


def smoke(width):
    page = browser.new_page(viewport={'width':width,'height':820})
    page.set_default_timeout(3200)
    errors = []
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto((Path(__file__).parent.resolve()/'lab/index.html').as_uri())
    page.click('#submit')
    assert page.inner_text('#error')
    page.click('#blind')
    assert not page.locator('#peek').count()
    page.click('details:has(#reviewLang) summary')
    page.fill('[data-check="B"][data-field="claim"]','Four tickets')
    page.select_option('[data-check="B"][data-field="finding"]','contradicted')
    page.click('#lang')
    page.fill('#reason','Ví dụ <img src=x> & test')
    page.reload()
    assert 'Ví dụ' in page.input_value('#reason')
    for s,score in [('A',5),('B',2)]:
        for i in range(7):
            page.locator(f'[data-side="{s}"][data-index="{i}"]').nth(score-1).click()
    page.check('[data-flag="B"]')
    page.click('#submit')
    assert 'category' in page.inner_text('#error')
    page.check('[data-err="fact"][data-s="B"]')
    page.click('#submit')
    assert '100/100' in page.inner_text('.result')
    assert page.locator('img').count()==0
    page.click('[data-page="1"]')
    page.fill('#query','IT-100')
    assert page.locator('[data-id]').count()==1
    page.click('[data-page="3"]')
    for i,value in enumerate(['Test','<i>A</i>','B']):
        page.fill(f'textarea[data-index="{i}"]',value)
    page.click('form button')
    assert page.inner_text('.card.a div')=='<i>A</i>'
    page.click('[data-page="2"]')
    with page.expect_download() as exp:
        page.click('#jsonl')
    payload=exp.value.path().read_bytes()
    assert json.loads(payload)['review']['evidence']['B']['finding']=='contradicted'
    page.set_input_files('#compare',dict(name='peer.jsonl',mimeType='application/json',buffer=payload))
    page.get_by_text('1/1 · 100.0% · Cohen κ —').wait_for()
    for name in ['json','csv']:
        with page.expect_download() as info:
            page.click('#'+name)
        content=info.value.path().read_text()
        if name=='json':
            item=json.loads(content)[0]
            assert item['answers']['A'] and item['A']==100 and item['preference']=='A'
        else:
            assert 'IT-001,tickets,100,40,A' in content
    page.click('[data-id="IT-001"]')
    page.click('#edit')
    assert page.input_value('#reason').startswith('Ví dụ')
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not errors,errors
    page.close()


if __name__=='__main__':
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"),headless=True)
        for width in [360,1280]:
            smoke(width)
            print(width,'passed')
        browser.close()
