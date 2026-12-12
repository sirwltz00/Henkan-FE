"""Console worker for Henkan FE's frozen GUI application.

The GUI launches this helper with redirected stdout/stderr so task output appears in its
activity console. It is not intended to be launched directly by users.
"""
import sys
import threading
import time


HEARTBEAT_SECONDS = 30


def _start_heartbeat():
    """Emit a flushed heartbeat every 30 seconds until the task exits."""
    stop_event = threading.Event()
    started = time.monotonic()

    def report():
        while not stop_event.wait(HEARTBEAT_SECONDS):
            elapsed = int(time.monotonic() - started)
            minutes, seconds = divmod(elapsed, 60)
            print('[HenkanFEWorker] Still working... %d:%02d elapsed.' % (minutes, seconds),
                  flush=True)

    thread = threading.Thread(target=report, name='HenkanFEWorkerHeartbeat', daemon=True)
    thread.start()
    return stop_event, thread


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        if stream is not None and hasattr(stream, 'reconfigure'):
            stream.reconfigure(encoding='utf-8', errors='replace', line_buffering=True, write_through=True)
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        print("HenkanFEWorker is an internal helper. Launch HenkanFE.exe instead.", flush=True)
        return 2

    mode, *args = argv
    if mode not in ("--cli", "--qa"):
        print("Unknown worker mode: %s" % mode, flush=True)
        return 2

    task_name = 'CLI' if mode == '--cli' else 'Audio QA'
    print('[HenkanFEWorker] Started %s task.' % task_name, flush=True)
    stop_event, thread = _start_heartbeat()
    try:
        if mode == "--cli":
            import henkan
            sys.argv = ["henkan.py", *args]
            return henkan.main()
        from tools.qa import main as qa_main
        return qa_main(args)
    finally:
        stop_event.set()
        thread.join(timeout=1.0)


if __name__ == "__main__":
    raise SystemExit(main())
