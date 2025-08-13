import json
from scrapyscript import Job, Processor
from spiders import PythonSpider


processor = Processor(settings=None)


def main():
    job = Job(PythonSpider)
    results = processor.run(job)

    print("_" * 40)
    print (results)
    
    with open("TEST.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main()