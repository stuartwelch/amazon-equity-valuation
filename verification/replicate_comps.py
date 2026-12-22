"""Independent replication: reads inputs only, rebuilds the valuation in plain Python, compares with the workbook."""
import openpyxl,statistics as st,os
d=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","workbooks")
L=lambda f:openpyxl.load_workbook(os.path.join(d,f),data_only=True)
# --- AMZN comps
b=L('AMZN_Comparable_Companies.xlsx');I=b['Inputs']
def m(c):
    v=lambda r:I[f'{c}{r}'].value or 0
    cap=v(7)*v(9);ev=cap+v(10)-v(11)+v(12)-v(13);return cap/(v(18)+v(19)),ev/(v(16)+v(17)),ev/v(15)
P=[m(c) for c in 'CDEFG'];med=[st.median(x) for x in zip(*P)];v=lambda r:I[f'B{r}'].value or 0
pe=med[0]*(v(18)+v(19))/v(9);ee=(med[1]*(v(16)+v(17))-v(10)+v(11)-v(12)+v(13))/v(9)
print('AMZN comps medians',[round(x,2) for x in med],'base',round((pe+ee)/2,4),b['Summary']['C25'].value,'P/E value',round(pe,2),'EV/EBITDA value',round(ee,2))
