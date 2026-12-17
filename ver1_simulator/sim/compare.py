"""So sánh dữ liệu mô phỏng với dữ liệu thật (Google Form người thật).
Kết quả là một mục rất đắt cho báo cáo: 'Giả định ban đầu vs dữ liệu thật' -
cho thấy nhóm đã kiểm chứng giả định thay vì tin vào suy đoán (slide Buổi 2)."""
from .analyze import load_responses, stats
from .util import md_table


def run(form, ai_csvs, real_csvs, out_md, chart_dir, log=print):
    ai_rows, _ = load_responses(form, ai_csvs)
    real_rows, miss = load_responses(form, real_csvs)
    if not ai_rows or not real_rows:
        raise SystemExit("❌ Cần cả dữ liệu mô phỏng (output/1_thau_cam/khao_sat.csv) và dữ liệu thật (data/thuc_te/*.csv)")
    A, R = stats(form, ai_rows), stats(form, real_rows)
    gaps = []
    md = ["# Mô phỏng vs Thực tế", "",
          f"- Mô phỏng: n = {len(ai_rows)} · Người thật: n = {len(real_rows)}", ""]
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        chart_dir.mkdir(parents=True, exist_ok=True)
    except ImportError:
        plt = None
    for q in form["cau_hoi"]:
        if q["loai"] == "text" or q["id"] in miss:
            continue
        a, r = A[q["id"]], R[q["id"]]
        if not a["n"] or not r["n"]:
            continue
        md.append(f"### {q['id']}. {q['tieu_de']}")
        labels = list(a["dist"].keys())
        pa = [100 * a["dist"][k] / a["n"] for k in labels]
        pr = [100 * r["dist"][k] / r["n"] for k in labels]
        if q["loai"] == "scale":
            d = a["mean"] - r["mean"]
            gaps.append((abs(d) / (q["max"] - q["min"]), q, f"TB mô phỏng {a['mean']:.2f} vs thật {r['mean']:.2f}"))
            md.append(f"Trung bình: mô phỏng **{a['mean']:.2f}** · Thật **{r['mean']:.2f}** · Lệch **{d:+.2f}**")
        else:
            diffs = [(abs(x - y), k, x, y) for k, x, y in zip(labels, pa, pr)]
            big = max(diffs)
            gaps.append((big[0] / 100, q, f"'{big[1]}': mô phỏng {big[2]:.0f}% vs thật {big[3]:.0f}%"))
        md.append(md_table(["Lựa chọn", "Mô phỏng %", "Thật %", "Lệch (điểm %)"],
                           [[k, f"{x:.0f}", f"{y:.0f}", f"{x - y:+.0f}"] for k, x, y in zip(labels, pa, pr)]))
        if plt:
            import numpy as np
            fig, ax = plt.subplots(figsize=(7, 0.5 * len(labels) + 1.5))
            idx = np.arange(len(labels))
            ax.barh(idx + 0.2, pa, 0.4, label="Mô phỏng", color="#C44E52")
            ax.barh(idx - 0.2, pr, 0.4, label="Người thật", color="#4C72B0")
            ax.set_yticks(idx, [str(l) for l in labels])
            ax.invert_yaxis()
            ax.set_xlabel("% người trả lời")
            ax.set_title(q["tieu_de"], fontsize=9)
            ax.legend(fontsize=8)
            ax.spines[["top", "right"]].set_visible(False)
            fig.tight_layout()
            f = chart_dir / f"so_sanh_{q['id']}.png"
            fig.savefig(f, dpi=150)
            plt.close("all")
            md.append(f"\n![{q['id']}]({f.relative_to(out_md.parent).as_posix()})")
        md.append("")
    gaps.sort(key=lambda g: -g[0])
    summary = ["## Tóm tắt: Mô phỏng lệch thực tế nhiều nhất ở đâu?", ""]
    summary += [f"{i + 1}. **{q['tieu_de']}** - {txt}" for i, (_, q, txt) in enumerate(gaps[:5])]
    summary += ["", "→ Những câu lệch lớn chính là chỗ **giả định của nhóm sai** - đưa vào báo cáo phần "
                "Thấu cảm/Xác định vấn đề như bằng chứng đã kiểm chứng giả định với người dùng thật.", ""]
    out_md.write_text("\n".join(md[:4] + summary + md[4:]), encoding="utf-8")
    log(f"📊 Đã ghi {out_md}")
