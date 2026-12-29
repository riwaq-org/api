
def main() -> None:
    import uvicorn
    uvicorn.run("riwaq_api.main:app", reload=True)
