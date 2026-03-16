
from ._bridge import call_matlab_function

def v_stdspectrum(*args, nout=1, **kwargs):
    return call_matlab_function('v_stdspectrum', *args, nout=nout, **kwargs)
