
from physics import lagrange_points
m1 = 5.972e24
m2 = 7.342e22
for k, v in lagrange_points(m1, m2).items():
    print(k, v)
