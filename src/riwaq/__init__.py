
def main() -> None:
    import uvicorn
    uvicorn.run("riwaq.main:app", reload=True)
