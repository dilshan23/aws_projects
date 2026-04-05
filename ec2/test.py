  GNU nano 7.2                                                                             test.py                                                                                       
import asyncio
from playwright.async_api import async_playwright
import ollama

async def analyze_webpage(url):
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        await page.goto(url)

        # Take a screenshot
        screenshot_path = "page_view.png"
        await page.screenshot(path=screenshot_path)
        await browser.close()

        # Send to Gemma 4 via Ollama
        with open(screenshot_path, 'rb') as img:
            response = ollama.chat(
                model='gemma4',
                messages=[{
                    'role': 'user',
                    'content': 'Look at this screenshot of a website. Identify the jobs',
                    'images': [img.read()]
                }]
            )
            print("Gemma 4 Analysis:\n", response['message']['content'])

asyncio.run(analyze_webpage("https://topjobs.lk"))
