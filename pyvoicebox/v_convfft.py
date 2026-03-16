
from ._bridge import call_matlab_function

def v_convfft(*args, nout=1, **kwargs):
    return call_matlab_function('v_convfft', *args, nout=nout, **kwargs)
