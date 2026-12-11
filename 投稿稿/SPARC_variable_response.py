"""Reproduce the SPARC radial regressions and held-out speed tables.

Run python SPARC_variable_response.py [Rotmod_LTG.zip] with numpy, scipy,
requests and matplotlib installed. Without a path the script downloads the
published SPARC rotation models (Zenodo record 16284118). It writes the
diagnostic plot beside the script and prints the prediction errors in dex.
"""
from pathlib import Path
from io import BytesIO
from zipfile import ZipFile
import sys
import numpy as np
import requests
from scipy.optimize import least_squares
import matplotlib.pyplot as plt

out = Path(__file__).resolve().parent
url = "https://zenodo.org/records/16284118/files/Rotmod_LTG.zip?download=1"
if len(sys.argv) > 1:
    raw = Path(sys.argv[1]).read_bytes()
else:
    response = requests.get(url, timeout=60)
    response.raise_for_status()
    raw = response.content

rows, ids = [], []
with ZipFile(BytesIO(raw)) as archive:
    names = sorted(p for p in archive.namelist() if p.endswith("_rotmod.dat") and not p.startswith("__"))
    for number, name in enumerate(names):
        table = np.loadtxt(archive.open(name), ndmin=2)
        rows.extend(table)
        ids.extend([number] * len(table))
radius, velocity, err, gas, disk, bulge = np.array(rows).T[:6]
g = velocity**2 / (radius * 3.085677581491367e13)
baryonic = gas*abs(gas) + 0.5*disk*abs(disk) + 0.7*bulge*abs(bulge)
valid = (baryonic > 0) & (g > 0) & (radius > 0) & (velocity > 0)
sel = valid & (g >= 2e-11) & (g <= 4e-9)
x = np.log10(g[sel])
y = np.log10(velocity[sel]**2/baryonic[sel])
gal = np.array(ids)[sel]
slope, intercept = np.polyfit(x, y, 1)
rms = np.std(y - slope*x - intercept)
print("galaxies, rows, valid, fitted, fitted galaxies:", len(names), len(g), valid.sum(), sel.sum(), len(set(gal)))
print("OLS slope, intercept, rms dex:", slope, intercept, rms)
# Resample galaxies as blocks, keeping all selected radii in each block.
groups = np.unique(gal)
stats = np.array([[np.sum(gal==i), x[gal==i].sum(), y[gal==i].sum(),
                   (x[gal==i]**2).sum(), (x[gal==i]*y[gal==i]).sum()] for i in groups])
rng = np.random.default_rng(20261208)
n, sx, sy, sxx, sxy = stats[rng.integers(len(groups), size=(2000,len(groups)))].sum(axis=1).T
print("galaxy-block bootstrap n 2.5/97.5 percentiles:", np.percentile(-(sxy-sx*sy/n)/(sxx-sx*sx/n),[2.5,97.5]))
# Free amplitude is profiled analytically at every trial. Scan transition scales
# well outside the data window to expose a power-law tail with no plateau.
def log_k(x, transition, exponent):
    return -np.logaddexp(0, np.log(10)*exponent*(x-transition))/np.log(10)
def profile(transition):
    def residual(par):
        lk = log_k(x, transition, par[0])
        return (y-lk).mean()+lk-y
    exponent = least_squares(residual, [0.4],bounds=(0.00001,8)).x[0]
    lk = log_k(x,transition,exponent)
    return exponent, (y-lk).mean(), np.sqrt(np.mean(residual([exponent])**2))
grid = np.linspace(-45,-6,157)
results = [profile(q) for q in grid]
for q in (-12,-16,-25,-45):
    print("log10(gK), nK, log10(A), rms:", q,*profile(q))
print("minimum scanned rms:", min(t[2] for t in results))

fig, ax = plt.subplots(figsize=(6,3.4),layout="constrained")
ax.scatter(g[valid],velocity[valid]**2/baryonic[valid],s=3,color="0.75",rasterized=True,label="Valid radial points")
gx=np.linspace(x.min(),x.max(),200)
ax.plot(10**gx,10**(slope*gx+intercept),label="Power law (fit window)")
ne, la, _ = profile(-12)
ax.plot(10**gx,10**(la+log_k(gx,-12,ne)),ls="--",label="Bounded profile, fixed transition at $10^{-12}$")
ax.set(xscale="log",yscale="log",xlabel=r"Observed acceleration $g$ (m s$^{-2}$)",ylabel=r"$v_{\rm obs}^2/v_{\rm bar}^2$")
ax.legend(fontsize=8)
fig.savefig(out/"SPARC_variable_response.png",dpi=180)


# Forward check: fit observed log acceleration from baryonic acceleration.
# In the large-g/gK limit, g^(1+nK)=D*g_bar. No g_obs in the predictor.
xb = np.log10(baryonic[sel]/(radius[sel]*3.085677581491367e13))
m, b = np.polyfit(xb, x, 1)
print("conditional forward tail: log(g) slope, nK, rms log(g):", m, 1/m-1, np.std(x-m*xb-b))


# Entire-galaxy holdout; all positive valid rows, no observed-acceleration window.
# Each training fit minimizes unweighted log-acceleration residuals.
gx = np.log10(baryonic[valid] / (radius[valid] * 3.085677581491367e13))
gy = np.log10(g[valid])
which = np.asarray(ids)[valid]
errors = []
def empirical_rar(log_bar, log_scale):
    return log_bar - np.log10(-np.expm1(-10**((log_bar-log_scale)/2)))
for group in np.unique(which):
    test = which == group
    train = ~test
    slope, intercept = np.polyfit(gx[train], gy[train], 1)
    scale = least_squares(lambda p: empirical_rar(gx[train], p[0])-gy[train], [-10.0]).x[0]
    estimates = [gx[test], gx[test]*slope+intercept, empirical_rar(gx[test],scale)]
    # At fixed radius log velocity residual = half the log acceleration residual.
    errors.append((np.column_stack(estimates)-gy[test,None])/2)
rms_point = np.sqrt(np.mean(np.vstack(errors)**2, axis=0))
rms_galaxy = np.sqrt(np.mean([np.mean(e**2,axis=0) for e in errors], axis=0))
print("held-out galaxies, positive rows:",len(errors),sum(map(len,errors)))
print("velocity RMS dex [baryons, power-law tail, empirical RAR], point/equal-galaxy weights:",rms_point,rms_galaxy)


# Low-acceleration extrapolation on the outermost valid radius of new galaxies.
# Thresholds refer only to baryonic acceleration; observed speeds are the target.
from scipy.special import expit
idx = np.flatnonzero(valid)
bar_all = baryonic / (radius * 3.085677581491367e13)
all_ids = np.asarray(ids)
outer = []
for gid in np.unique(all_ids[idx]):
    group = idx[all_ids[idx] == gid]
    endpoint = group[np.argmax(radius[group])]
    if bar_all[endpoint] < 2e-12:
        outer.append(endpoint)
outer = np.asarray(outer)
training = idx[(bar_all[idx] >= 2e-11) & ~np.isin(all_ids[idx], all_ids[outer])]
xtrain, ytrain = np.log10(bar_all[training]), np.log10(g[training])
xtest = np.log10(bar_all[outer])
def log_response(xbar, p, log_gk):
    # Solve z + log10(1 + 10^(n*(z-log_gk))) = xbar+logA.
    log_a, n_k = p
    z = xbar + log_a
    for _ in range(18):
        arg = np.log(10)*n_k*(z-log_gk)
        residual = z + np.logaddexp(0,arg)/np.log(10) - xbar - log_a
        z = z - residual/(1+n_k*expit(arg))
    return z

pred = []
print("outer holdout, train radii and galaxies:", len(outer), len(training), len(set(all_ids[training])))
for transition in [-10., -12., -16.]:
    fit = least_squares(lambda p: log_response(xtrain,p,transition)-ytrain,
                        [2,0.5],bounds=([-5,0.00001],[15,8]))
    pred.append(log_response(xtest,fit.x,transition))
    print("gK log10, log10A, nK, training rms logv:",transition,*fit.x,np.sqrt(np.mean(fit.fun**2))/2)
scale=least_squares(lambda p: empirical_rar(xtrain,p[0])-ytrain,[-10.]).x[0]
pred.append(empirical_rar(xtest,scale))
vpred=np.sqrt(10**np.column_stack(pred)*radius[outer,None]*3.085677581491367e13)
resid=np.log10(vpred/velocity[outer,None])
print("outer velocity rms and median signed log10(pred/obs):",np.sqrt(np.mean(resid**2,axis=0)),np.median(resid,axis=0))
order=np.argsort(bar_all[outer])
for j in order:
    i=outer[j]
    print("low-gbar endpoint:",names[all_ids[i]],radius[i],bar_all[i],velocity[i],err[i],vpred[j].round(2))
