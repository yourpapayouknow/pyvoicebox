
from ._bridge import call_matlab_function

def v_findpeaks(*args, nout=1, **kwargs):
    return call_matlab_function('v_findpeaks', *args, nout=nout, **kwargs)
