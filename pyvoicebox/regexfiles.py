
from ._bridge import call_matlab_function

def regexfiles(*args, nout=1, **kwargs):
    return call_matlab_function('regexfiles', *args, nout=nout, **kwargs)
