"""Tests for the subprocess dispatcher used by frozen Windows builds."""
import os
import subprocess
import sys
import threading
import time
import types

import henkan_worker


def test_worker_dispatches_cli_and_sets_argv(monkeypatch):
    fake = types.ModuleType('henkan')
    seen = {}

    def run():
        seen['argv'] = list(sys.argv)
        return 7

    fake.main = run
    monkeypatch.setitem(sys.modules, 'henkan', fake)

    assert henkan_worker.main(['--cli', 'convert', 'bank', 'out']) == 7
    assert seen['argv'] == ['henkan.py', 'convert', 'bank', 'out']


def test_worker_dispatches_audio_qa(monkeypatch):
    package = types.ModuleType('tools')
    package.__path__ = []
    qa = types.ModuleType('tools.qa')
    seen = {}

    def run(args):
        seen['args'] = args
        return 0

    qa.main = run
    monkeypatch.setitem(sys.modules, 'tools', package)
    monkeypatch.setitem(sys.modules, 'tools.qa', qa)

    assert henkan_worker.main(['--qa', 'converted-folder']) == 0
    assert seen['args'] == ['converted-folder']


def test_worker_rejects_unknown_mode():
    assert henkan_worker.main(['--not-a-mode']) == 2


def test_worker_heartbeat_emits_periodic_flushed_status(monkeypatch, capsys):
    monkeypatch.setattr(henkan_worker, 'HEARTBEAT_SECONDS', 0.01)
    stop_event, thread = henkan_worker._start_heartbeat()
    try:
        time.sleep(0.045)
    finally:
        stop_event.set()
        thread.join(timeout=1.0)

    output = capsys.readouterr().out
    assert output.count('[HenkanFEWorker] Still working...') >= 2
    assert not thread.is_alive()


def test_native_thread_setting_is_bounded_and_overridable():
    # Isolate environment changes from NumPy/OpenBLAS in the pytest process.
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    script = (
        "import os; "
        "from u2v.performance import configure_native_threads; "
        "os.environ.pop('HENKAN_NUM_THREADS', None); "
        "assert configure_native_threads() == 2; "
        "assert os.environ['OPENBLAS_NUM_THREADS'] == '2'; "
        "os.environ['HENKAN_NUM_THREADS'] = '12'; "
        "assert configure_native_threads() == 12; "
        "assert os.environ['OPENBLAS_NUM_THREADS'] == '12'"
    )
    result = subprocess.run([sys.executable, '-c', script], cwd=project_root,
                            capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, result.stderr
