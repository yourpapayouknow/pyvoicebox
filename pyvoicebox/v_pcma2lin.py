
from ._bridge import call_matlab_function

def v_pcma2lin(*args, nout=1, **kwargs):
    return call_matlab_function('v_pcma2lin', *args, nout=nout, **kwargs)
