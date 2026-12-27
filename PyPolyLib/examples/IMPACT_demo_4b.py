from pypolylib import LBL, Transfo


a = LBL("{(i, j) | 1 <= i, 13i <= 50j <= 15i}")
t = Transfo("(i, j -> i+2j)")

ta = t(a)

# plot:
# t(a).plot(subplot=True); a.plot()


#########################################################################
# show t(a) in its full space with its existential variable
# and t(a).zdomain()
ta_full = eval(str(ta).replace("(i)", "(i,j)"))
ta.zdomain().plot(subplot=True); ta_full.plot(zoom=20)
