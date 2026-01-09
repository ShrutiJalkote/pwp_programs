class data_hide:
    __pri_variable=15
    _prot_variable=20
t=data_hide()
print("private variable",t._data_hide__pri_variable)  #indirect
print("protected variable",t._prot_variable)
