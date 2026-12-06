import asyncio
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1200,'height':630})
        await pg.goto('file://' + __import__('os').path.abspath('card.html') + ''); await pg.wait_for_timeout(600)
        await pg.screenshot(path='../og-skills.png'); await b.close()
asyncio.run(main())
