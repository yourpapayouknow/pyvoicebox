
from ._bridge import call_matlab_function

def zoomfft(*args, nout=1, **kwargs):
    return call_matlab_function('zoomfft', *args, nout=nout, **kwargs)
