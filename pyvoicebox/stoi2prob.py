
from ._bridge import call_matlab_function

def stoi2prob(*args, nout=1, **kwargs):
    return call_matlab_function('stoi2prob', *args, nout=nout, **kwargs)
