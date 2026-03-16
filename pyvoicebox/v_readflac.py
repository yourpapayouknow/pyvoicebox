
from ._bridge import call_matlab_function

def v_readflac(*args, nout=1, **kwargs):
    return call_matlab_function('v_readflac', *args, nout=nout, **kwargs)
