
from ._bridge import call_matlab_function

def v_pesq2mos(*args, nout=1, **kwargs):
    return call_matlab_function('v_pesq2mos', *args, nout=nout, **kwargs)
