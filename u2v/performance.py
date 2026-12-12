"""Runtime performance controls shared by Henkan FE command-line entry points."""
import os


def configure_native_threads():
    """Limit small/medium NumPy kernels to a sensible number of native threads.

    Oversized OpenBLAS/MKL thread pools add significant scheduling overhead to
    the converter's many short spectral matrix operations, especially on
    mobile CPUs. The setting is process-local and can be overridden with
    HENKAN_NUM_THREADS (1–16).
    """
    raw = os.environ.get('HENKAN_NUM_THREADS', '2').strip()
    try:
        threads = max(1, min(16, int(raw)))
    except ValueError:
        threads = 2

    for name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS',
                 'NUMEXPR_NUM_THREADS', 'VECLIB_MAXIMUM_THREADS', 'BLIS_NUM_THREADS'):
        os.environ[name] = str(threads)
    return threads
