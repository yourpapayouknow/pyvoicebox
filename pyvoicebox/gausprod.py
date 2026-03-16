
from ._bridge import call_matlab_function

def gausprod(*args, nout=1, **kwargs):
    return call_matlab_function('gausprod', *args, nout=nout, **kwargs)
