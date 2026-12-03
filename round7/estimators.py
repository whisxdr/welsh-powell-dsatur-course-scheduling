import csv, statistics as st
p="results/frozen/v8/raw_results.csv"
rows=list(csv.DictReader(open(p,encoding="utf-8")))
wp=[float(r["wp_time_median_s"]) for r in rows]
ds=[float(r["ds_time_median_s"]) for r in rows]
wp_mean_col=[float(r["wp_time_mean_s"]) for r in rows]
ds_mean_col=[float(r["ds_time_mean_s"]) for r in rows]
print("n",len(rows))
print("T_mean_ratio_of_means_medians %.6f"%(sum(ds)/sum(wp)))
print("T_median_ratio_of_medians %.6f"%(st.median(ds)/st.median(wp)))
print("T_paired_mean_of_ratios %.6f"%(st.mean([d/w for d,w in zip(ds,wp)])))
print("ratio_of_column_means %.6f"%(sum(ds_mean_col)/sum(wp_mean_col)))
print("key_numbers overall_runtime_ratio check from analysis source = median-of-medians")
import json
k=json.load(open("results/frozen/v8/key_numbers.json",encoding="utf-8"))
print("frozen key overall_runtime_ratio",k.get("overall_runtime_ratio"))
# by scenario table VIII uses median per cell
for p_ in ["0.1","0.3","0.5","0.7"]:
    w=[float(r["wp_time_median_s"]) for r in rows if r.get("p")==p_]
    d=[float(r["ds_time_median_s"]) for r in rows if r.get("p")==p_]
    if w: print("p",p_,"median-ratio %.4f"%(st.median(d)/st.median(w)),"mean-ratio %.4f"%(sum(d)/sum(w)))
