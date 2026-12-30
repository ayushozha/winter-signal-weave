from playwright.sync_api import expect

def run(p,narrow,snap,out):
    el=p.locator
    click=lambda q: el(q).click()
    def still(key):
        p.evaluate("window.scrollTo(0,0)")
        snap(key)
    expect(el('#span')).to_have_text('± 10.00')
    still('step1')
    el('#coupling').select_option('-1')
    expect(el('#grid')).to_contain_text('-0.5')
    still('step2')
    click('#mode')
    expect(el('#span')).to_have_text('± 1.00')
    still('step3')
    with p.expect_download() as transfer:
        click('#download')
    assert transfer.value.suggested_filename=='signal-weave.json'
