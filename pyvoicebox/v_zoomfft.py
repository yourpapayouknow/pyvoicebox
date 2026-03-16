
from ._bridge import call_matlab_function

def v_zoomfft(*args, nout=1, **kwargs):
    return call_matlab_function('v_zoomfft', *args, nout=nout, **kwargs)
