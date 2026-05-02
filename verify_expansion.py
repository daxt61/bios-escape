import asyncio
from playwright.async_api import async_playwright
import os

async def verify():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        path = "file://" + os.path.abspath("bios_nightmare_v3.html")
        await page.goto(path)

        # Chapter 1
        await asyncio.sleep(5)
        await page.keyboard.press("Enter")
        # Chapter 2
        await asyncio.sleep(5)
        await page.keyboard.press("Enter")
        # Chapter 3
        await asyncio.sleep(5)
        await page.keyboard.press("Enter")

        # POST
        await asyncio.sleep(10)
        await page.keyboard.press("Enter")

        # BIOS
        await asyncio.sleep(5)
        await page.screenshot(path="bios_main.png")

        # Check tabs
        for i in range(1, 5):
            await page.keyboard.press("ArrowRight")
            await asyncio.sleep(1)
            await page.screenshot(path=f"bios_tab_{i}.png")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(verify())
