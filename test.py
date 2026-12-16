import asyncio, json, sys
from playwright.async_api import async_playwright

BASE = "http://127.0.0.1:8771/index.html"
OUT = {}

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        errors = []

        # ---------- PC ----------
        ctx = await browser.new_context(viewport={"width":1280,"height":800}, device_scale_factor=1)
        page = await ctx.new_page()
        page.on("console", lambda m: errors.append(f"[console.{m.type}] {m.text}") if m.type in ("error","warning") else None)
        page.on("pageerror", lambda e: errors.append(f"[pageerror] {e}"))
        await page.goto(BASE, wait_until="networkidle")
        await page.wait_for_timeout(1200)

        OUT['pc_cards'] = await page.locator(".grid .card").count()
        OUT['pc_title'] = await page.title()
        await page.screenshot(path="downloads/yt-vault-home.png", full_page=False)

        # chips filter
        await page.locator('.chip', has_text="공부").first.click()
        await page.wait_for_timeout(300)
        OUT['pc_chip_study'] = await page.locator(".grid .card").count()
        await page.locator('.chip', has_text="전체").first.click()
        await page.wait_for_timeout(300)
        OUT['pc_chip_all'] = await page.locator(".grid .card").count()

        # search
        await page.fill("#q", "TED")
        await page.wait_for_timeout(400)
        OUT['pc_search_TED'] = await page.locator(".grid .card").count()
        OUT['pc_search_head'] = (await page.locator(".sec-head h1").first.inner_text()).strip()
        await page.click("#qClear")
        await page.wait_for_timeout(400)
        OUT['pc_search_cleared'] = await page.locator(".grid .card").count()

        # add video flow
        await page.click("[data-act=open-add]")
        await page.wait_for_timeout(300)
        OUT['modal_open'] = await page.locator(".modal-card").count()
        await page.fill("#f-url", "https://youtu.be/aqz-KE-bpKQ?si=test")
        await page.wait_for_timeout(500)
        OUT['preview_img_src'] = await page.locator("#prev img").get_attribute("src")
        # wait for oembed title autofill (may fail offline)
        for _ in range(20):
            t = await page.input_value("#f-title")
            if t.strip(): break
            await page.wait_for_timeout(250)
        OUT['autofilled_title'] = await page.input_value("#f-title")
        OUT['autofilled_channel'] = await page.input_value("#f-channel")
        if not (await page.input_value("#f-title")).strip():
            await page.fill("#f-title", "Big Buck Bunny (자동 제목 실패 시 수동)")
        await page.select_option("#f-cat", "공부")
        await page.fill("#f-memo", "테스트로 저장한 영상입니다.\n두 번째 줄 메모.")
        await page.screenshot(path="downloads/yt-vault-add-modal.png")
        await page.click("[data-act=submit-add]")
        await page.wait_for_timeout(500)
        OUT['after_add_count'] = await page.locator(".grid .card").count()
        OUT['stored_count'] = await page.evaluate("MyTube.videos.length")

        # open watch
        await page.locator(".grid .card").first.click()
        await page.wait_for_timeout(900)
        OUT['watch_url'] = page.url
        OUT['iframe_src'] = await page.locator(".player iframe").get_attribute("src")
        OUT['watch_title'] = (await page.locator(".w-title").inner_text()).strip()
        OUT['rail_items'] = await page.locator(".rail-item").count()
        await page.screenshot(path="downloads/yt-vault-watch.png")

        # like
        await page.click("[data-act=like]")
        await page.wait_for_timeout(300)
        OUT['liked_count'] = await page.evaluate("MyTube.liked.length")
        OUT['like_btn_text'] = (await page.locator("[data-act=like]").inner_text()).strip()

        # desc toggle
        await page.click(".w-desc")
        await page.wait_for_timeout(200)
        OUT['desc_open'] = await page.locator(".w-desc.open").count()

        # history recorded
        OUT['history_len'] = await page.evaluate("MyTube.history.length")

        # rail click -> switch video
        if await page.locator(".rail-item").count():
            await page.locator(".rail-item").first.click()
            await page.wait_for_timeout(700)
            OUT['iframe_src_after_switch'] = await page.locator(".player iframe").get_attribute("src")

        # back home via logo
        await page.click(".brand")
        await page.wait_for_timeout(400)
        OUT['home_after_logo'] = await page.locator(".grid .card").count()

        # theme toggle
        before = await page.evaluate("document.documentElement.getAttribute('data-theme')")
        await page.click("[data-act=theme]")
        await page.wait_for_timeout(300)
        after = await page.evaluate("document.documentElement.getAttribute('data-theme')")
        OUT['theme'] = f"{before} -> {after}"
        OUT['bg_light'] = await page.evaluate("getComputedStyle(document.body).backgroundColor")
        await page.screenshot(path="downloads/yt-vault-light.png")
        await page.reload(wait_until="networkidle")
        await page.wait_for_timeout(600)
        OUT['theme_persist'] = await page.evaluate("document.documentElement.getAttribute('data-theme')")
        await page.click("[data-act=theme]")   # back to dark
        await page.wait_for_timeout(300)

        # horizontal overflow check (PC)
        OUT['pc_overflow'] = await page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")

        # card menu popup
        await page.locator(".card .card-more").first.click(force=True)
        await page.wait_for_timeout(300)
        OUT['pop_items'] = await page.locator(".pop button").count()
        pop_text = await page.locator(".pop").inner_text()
        OUT['pop_text'] = pop_text.replace("\n"," | ")
        await page.screenshot(path="downloads/yt-vault-cardmenu.png")
        await page.keyboard.press("Escape")
        await page.wait_for_timeout(200)

        # playlist create via sidebar
        await page.click(".side [data-act=new-playlist]")
        await page.wait_for_timeout(300)
        await page.fill("#pl-name", "운동")
        await page.click("[data-act=submit-pl]")
        await page.wait_for_timeout(400)
        OUT['playlists'] = await page.evaluate("MyTube.playlists")
        OUT['chips_after_new'] = await page.locator(".chips .chip").count()

        # sidebar playlist nav
        await page.locator('.side .nav-item', has_text="운동").first.click()
        await page.wait_for_timeout(500)
        OUT['pl_view_url'] = page.url
        OUT['pl_view_empty'] = await page.locator(".empty").count()

        # backup export (download event)
        async with page.expect_download() as dl:
            await page.click("[data-act=backup]")
            await page.wait_for_timeout(200)
            await page.click(".pop button", position={"x":10,"y":10})
        download = await dl.value
        OUT['download_name'] = download.suggested_filename

        # localStorage keys
        OUT['ls_keys'] = await page.evaluate("Object.keys(localStorage).sort()")

        # export file path for import round-trip
        path = await download.path()
        OUT['export_bytes'] = __import__('os').path.getsize(path)

        # import round-trip (replace with same data)
        page.on("dialog", lambda d: asyncio.ensure_future(d.accept()))
        await page.set_input_files("#importFile", path)
        await page.wait_for_timeout(800)
        OUT['after_import'] = await page.evaluate("MyTube.videos.length")

        # delete flow via card menu (confirm accepted)
        await page.goto(BASE, wait_until="networkidle")
        await page.wait_for_timeout(600)
        before_del = await page.evaluate("MyTube.videos.length")
        await page.locator(".card .card-more").first.click(force=True)
        await page.wait_for_timeout(250)
        await page.locator(".pop button", has_text="삭제").click()
        await page.wait_for_timeout(600)
        OUT['delete_flow'] = f"{before_del} -> {await page.evaluate('MyTube.videos.length')}"
        # restore by importing backup
        await page.set_input_files("#importFile", path)
        await page.wait_for_timeout(800)
        OUT['restored'] = await page.evaluate("MyTube.videos.length")

        # mobile
        m = await ctx.new_page()
        await m.set_viewport_size({"width":390,"height":844})
        merr = []
        m.on("pageerror", lambda e: merr.append(str(e)))
        m.on("console", lambda msg: merr.append(f"[{msg.type}] {msg.text}") if msg.type=="error" else None)
        await m.goto(BASE, wait_until="networkidle")
        await m.wait_for_timeout(1000)
        OUT['mob_overflow'] = await m.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        OUT['mob_cards'] = await m.locator(".grid .card").count()
        OUT['mob_bnav'] = await m.locator("#bnav").is_visible()
        await m.screenshot(path="downloads/yt-vault-mobile.png")
        # drawer
        await m.click(".hdr [data-act=drawer]")
        await m.wait_for_timeout(400)
        OUT['mob_drawer_open'] = await m.evaluate("document.body.classList.contains('drawer')")
        await m.screenshot(path="downloads/yt-vault-mobile-drawer.png")
        await m.mouse.click(350, 400)
        await m.wait_for_timeout(300)
        # watch on mobile
        await m.locator(".grid .card").first.click()
        await m.wait_for_timeout(900)
        OUT['mob_watch_overflow'] = await m.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        OUT['mob_actions_h'] = await m.evaluate("document.querySelector('.w-actions').getBoundingClientRect().height")
        await m.screenshot(path="downloads/yt-vault-mobile-watch.png")
        # add modal on mobile
        await m.goto(BASE, wait_until="networkidle")
        await m.wait_for_timeout(500)
        await m.click(".fab")
        await m.wait_for_timeout(400)
        OUT['mob_modal_visible'] = await m.locator(".modal-card").is_visible()
        await m.screenshot(path="downloads/yt-vault-mobile-add.png")
        OUT['mob_errors'] = merr

        OUT['errors'] = errors
        await browser.close()

import traceback
try:
    asyncio.run(main())
except Exception:
    OUT["_FAILED"] = traceback.format_exc().splitlines()[-1]
print(json.dumps(OUT, ensure_ascii=False, indent=1))
