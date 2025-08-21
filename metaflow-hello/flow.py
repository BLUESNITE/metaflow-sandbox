from metaflow import FlowSpec, step

class HelloFlow(FlowSpec):
    """
    A simple Metaflow example that prints a few messages.
    Run this flow to validate that Metaflow is installed correctly.
    """

    @step
    def start(self):
        print("HelloFlow is starting.")
        self.next(self.hello)

    @step
    def hello(self):
        print("Metaflow says: Hi!")
        self.next(self.end)

    @step
    def end(self):
        print("HelloFlow is all done.")

if __name__ == "__main__":
    # Metaflow CLI 실행: python flow.py run
    HelloFlow()
