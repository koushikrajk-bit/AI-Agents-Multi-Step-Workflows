
import time


class WorkflowMetrics:
    def __init__(self):
        self.start_time = None
        self.end_time = None
        self.total_tokens = 0
        self.cost_per_1000_tokens = 0.002

    def start(self):
        self.start_time = time.time()

    def add_tokens(self, tokens):
        self.total_tokens += tokens

    def finish(self):
        self.end_time = time.time()

    def report(self, prospects_processed):
        elapsed = self.end_time - self.start_time
        estimated_cost = (
            self.total_tokens / 1000
        ) * self.cost_per_1000_tokens

        return {
            "execution_time_seconds": round(elapsed, 3),
            "total_tokens": self.total_tokens,
            "estimated_cost_usd": round(estimated_cost, 6),
            "prospects_processed": prospects_processed
        }


if __name__ == "__main__":
    metrics = WorkflowMetrics()

    metrics.start()
    metrics.add_tokens(1500)
    time.sleep(1)
    metrics.finish()

    print("WORKFLOW METRICS")
    print(metrics.report(prospects_processed=10))
