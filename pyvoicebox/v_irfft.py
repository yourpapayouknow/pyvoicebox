
from ._bridge import call_matlab_function

def v_irfft(*args, nout=1, **kwargs):
    return call_matlab_function('v_irfft', *args, nout=nout, **kwargs)
