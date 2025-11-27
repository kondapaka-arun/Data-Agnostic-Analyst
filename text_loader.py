from base_loader import BaseLoader

class TextLoader(BaseLoader):

    async def load_file(self, file):
        return (await file.read()).decode("utf-8")
