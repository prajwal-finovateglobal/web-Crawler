from browser_use import Agent, Browser, ChatBrowserUse
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
import os
import uvicorn
from typing import Any

load_dotenv()

BROWSER_USE_API_KEY = os.getenv("BROWSER_USE_API_KEY")
BROWSER_USE_MODEL = os.getenv("BROWSER_USE_MODEL", "bu-1-0")

app = FastAPI()

class BrowserUseRequest(BaseModel):
    task: str
    headless: bool = True

class BrowserUseResponse(BaseModel):
    result: str
    usage: Any  # UsageSummary object, will be serialized automatically

@app.get("/")
async def read_root():
    return {"message": "Web Crawler API is running"}

@app.post("/browser")
async def get_browser_use(request: BrowserUseRequest) -> BrowserUseResponse:
    browser = None
    try:
        browser = Browser(headless=request.headless)
        llm = ChatBrowserUse(model=BROWSER_USE_MODEL, api_key=BROWSER_USE_API_KEY)

        agent = Agent(
            task=request.task,
            llm=llm,
            browser=browser,
        )
        
        # Use await for async execution
        result = await agent.run()
        # Convert usage to dict (UsageSummary is a Pydantic model)
        usage_dict = result.usage.model_dump() if hasattr(result.usage, 'model_dump') else vars(result.usage)
        return BrowserUseResponse(result=result.final_result(), usage=usage_dict)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        # Clean up browser resources
        if browser:
            try:
                await browser.close()
            except:
                pass

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)