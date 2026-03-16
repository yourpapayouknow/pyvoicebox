
from ._bridge import call_matlab_function

def v_besratinv0(*args, nout=1, **kwargs):
    return call_matlab_function('v_besratinv0', *args, nout=nout, **kwargs)
