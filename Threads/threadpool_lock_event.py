from concurrent.futures import ThreadPoolExecutor, as_completed
import threading
import time
import random

# Shared synchronization primitives
start_event = threading.Event()
stop_event = threading.Event()
state_lock = threading.Lock()

# Shared mutable state
completed_items = []


def worker(task_id: int) -> str:
    print(f"{threading.current_thread().name} starting...")
    # 1. Wait until the coordinator signals all workers to begin
    start_event.wait()

    for step in range(1, 4):
        # 2. Check for global cancellation signal before doing work
        if stop_event.is_set():
            return f"{threading.current_thread().name} Task {task_id}: aborted at step {step}"

        # Simulate I/O work
        time.sleep(random.uniform(0.1, 0.4))

        # 3. Safely mutate shared state using a Lock
        with state_lock:
            completed_items.append((task_id, step))
            # Example trigger: stop all workers if total steps hit a limit
            if len(completed_items) >= 8:
                stop_event.set()

    return f"{threading.current_thread().name} Task {task_id}: finished"


def main():
    with ThreadPoolExecutor(max_workers=4, thread_name_prefix='worker') as executor:
        futures = [executor.submit(worker, i) for i in range(10)]

        print("Workers queued. Releasing start gate in 0.5s...")
        time.sleep(0.5)
        start_event.set()  # Unblocks all waiting workers at once

        for future in as_completed(futures):
            print(future.result())

    print(f"Total recorded steps: {len(completed_items)}")


if __name__ == "__main__":
    main()
