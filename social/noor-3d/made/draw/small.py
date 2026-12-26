# ---- pages of the Small World films (noor-3d/small)
IJ = 'الحمد لله رب العالمين. قرأ عليّ هذا الكتاب من أوله إلى آخره قراءة بحث وفهم، وقد أجزت له أن يرويه عني وأن يعلّمه للناس'
def ijaza(last, n=0):
    c = C(900, 1180); c.line([(70, 60), (830, 60), (830, 1120), (70, 1120)], 120, 3, True); c.text('إجازة', (450, 150), 110, 255, True); c.para(IJ, (120, 225, 780, 790), 74, lead=1.62); c.line([(180, 985), (720, 985)], 110, 2.5); last and c.text(last, (450, 930), 84, 255, True); return c
@art
def w_ij0(): return ijaza('')
@art
def w_ij1(): return ijaza('كتبه معلّمه يوسف')
@art
def w_ij2(): return ijaza('كتبه معلّمه إبراهيم')
@art
def w_ij3(): return ijaza('كتبه معلّمه سليمان')
@art
def w_ij4(): return ijaza('كتبه معلّمه عمر')
@art
def w_bk1(): c = C(900, 1180); c.para(IJ + ' ' + IJ + ' ' + IJ, (110, 70, 790, 1120), 66, lead=1.7); return c
