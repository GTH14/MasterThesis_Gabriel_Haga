#class class_optimizer:
#	comp_name = "",
#	geo_file = "", 
#	ref_tag = "",
#	file_name = "", 
#	tol_se_wing = "", 
#	inner_product_te = ""
#	def props(cls):   
#		return [i for i in cls.__dict__.keys() if i[:1] != '_']
#	def __init__(self):
#		properties = props(self)
#		for 

class Point:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    @property
    def x(self):
        return self._x

    @property
    def y(self):
        return self._y
        
