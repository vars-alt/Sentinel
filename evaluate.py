import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import accuracy_score,balanced_accuracy_score,precision_score,recall_score,f1_score,roc_auc_score,average_precision_score,confusion_matrix
def metrics_for(y,pred,scores=None):
    m={"accuracy":float(accuracy_score(y,pred)),"balanced_accuracy":float(balanced_accuracy_score(y,pred)),"precision":float(precision_score(y,pred,zero_division=0)),"recall":float(recall_score(y,pred,zero_division=0)),"f1":float(f1_score(y,pred,zero_division=0)),"confusion_matrix":confusion_matrix(y,pred).tolist()}
    if scores is not None and len(np.unique(y))==2: m.update(roc_auc=float(roc_auc_score(y,scores)),pr_auc=float(average_precision_score(y,scores)))
    return m
def save_cm(cm,path):
    fig,ax=plt.subplots(); ax.imshow(cm); ax.set_xlabel("Predicted"); ax.set_ylabel("True"); ax.set_title("Sentinel test confusion matrix")
    ax.set_xticks([0,1],labels=["Benign","Suspicious"]); ax.set_yticks([0,1],labels=["Benign","Suspicious"])
    for (i,j),v in np.ndenumerate(cm): ax.text(j,i,str(v),ha="center",va="center")
    fig.tight_layout(); fig.savefig(path,dpi=160); plt.close(fig)
