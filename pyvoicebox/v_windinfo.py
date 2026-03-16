
from ._bridge import call_matlab_function

def v_windinfo(*args, nout=1, **kwargs):
    return call_matlab_function('v_windinfo', *args, nout=nout, **kwargs)
