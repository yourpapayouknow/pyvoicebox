
from ._bridge import call_matlab_function

def rotqc2mc(*args, nout=1, **kwargs):
    return call_matlab_function('rotqc2mc', *args, nout=nout, **kwargs)
