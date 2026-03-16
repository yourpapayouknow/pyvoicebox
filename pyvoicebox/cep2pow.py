
from ._bridge import call_matlab_function

def cep2pow(*args, nout=1, **kwargs):
    return call_matlab_function('cep2pow', *args, nout=nout, **kwargs)
