
from ._bridge import call_matlab_function

def paramsetch(*args, nout=1, **kwargs):
    return call_matlab_function('paramsetch', *args, nout=nout, **kwargs)
