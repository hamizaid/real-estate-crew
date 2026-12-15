import logging, opentelemetry.sdk._logs as _l
if not hasattr(_l, 'LoggingHandler'): _l.LoggingHandler = logging.Handler
from real_estate_crew.crew import RealEstateCrew
def run(): return RealEstateCrew().crew().kickoff(inputs={'topic': 'Commercial Real Estate Trends 2026'})
def kickoff(): return run()
if __name__ == '__main__': print(run())
