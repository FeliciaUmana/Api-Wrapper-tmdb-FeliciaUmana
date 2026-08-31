'''
The one-command entry point. 
Creates a Pipeline and calls .run(), 
so the whole thing executes with python main.py.
'''

from tmdb.pipeline import Pipeline


def main():
    pipeline = Pipeline()
    report = pipeline.run()
    print(f"Report saved. Fetched {report['total_movies_fetched']} movies. "
          f"Average rating: {report['average_rating']:.2f}")


if __name__ == "__main__":
    main()