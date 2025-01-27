import numpy as np
import scipy as sp
def cst_function():
    pass
def spanwise_function(span_points):
    pass
def class_function(span_points, exponents):
    N1 = exponents[0]
    N2 = exponents[1]
    class_function_points = np.multiply(np.power(span_points,N1),np.power((1-span_points),N2))
    return class_function_points