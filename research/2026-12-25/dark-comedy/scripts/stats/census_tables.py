import pickle,panel
from common import *
d,pl,tu,be=panel.load();pickle.dump((d,pl,tu,be),open(os.path.join(C,'panel.pkl'),'wb'));print(d.shape)
