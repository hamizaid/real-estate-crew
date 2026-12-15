import logging
import opentelemetry.sdk._logs as _otel_logs

if not hasattr(_otel_logs, "LoggingHandler"):
    _otel_logs.LoggingHandler = logging.Handler

from real_estate_crew.crew import RealEstateCrew


def run():
    inputs = {"topic": "Commercial Real Estate Trends 2026"}
    return RealEstateCrew().crew().kickoff(inputs=inputs)


def kickoff():
    return run()


if __name__ == "__main__":
    print(run())
