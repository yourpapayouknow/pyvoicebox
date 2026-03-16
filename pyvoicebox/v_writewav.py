
from ._bridge import call_matlab_function

def v_writewav(*args, nout=1, **kwargs):
    return call_matlab_function('v_writewav', *args, nout=nout, **kwargs)
