"""Bước 1: sinh persona sinh viên ảo.
Đặc điểm (năm, ngành, vai trò, tính cách...) do CODE bốc theo phân bố trong config
để đảm bảo đa dạng; LLM chỉ "thổi hồn": hoàn cảnh, thói quen, nỗi đau, giọng nói."""
import json
import random

from .util import append_jsonl, read_jsonl, weighted_choice, write_csv

HO = ["Nguyễn", "Trần", "Lê", "Phạm", "Hoàng", "Huỳnh", "Phan", "Vũ", "Võ", "Đặng",
      "Bùi", "Đỗ", "Hồ", "Ngô", "Dương", "Lý", "Trương", "Đinh", "Lâm", "Mai"]
DEM_NAM = ["Văn", "Minh", "Quốc", "Đức", "Hoàng", "Gia", "Thành", "Tuấn", "Hữu", "Nhật"]
DEM_NU = ["Thị", "Ngọc", "Thu", "Khánh", "Bảo", "Phương", "Mỹ", "Thanh", "Hải", "Diệu"]
TEN_NAM = ["Khoa", "Huy", "Phúc", "Long", "Tài", "Khang", "Duy", "Nam", "Bảo", "Thịnh",
           "Kiệt", "Quân", "Vinh", "Hiếu", "Tín", "Đạt", "Lộc", "Sơn", "Tùng", "Hưng"]
TEN_NU = ["Vy", "Trâm", "Ngân", "Hân", "Linh", "My", "Thảo", "Uyên", "Nhi", "Trang",
          "Quyên", "Hà", "Yến", "Giang", "Châu", "Tiên", "Như", "Oanh", "Duyên", "Thư"]

FIELDS = ["boi_canh", "thoi_quen", "noi_dau", "dong_co", "cach_noi_chuyen", "cau_cua_mieng"]


def sample_traits(cfg, n, seed):
    rng = random.Random(seed)
    used, out = set(), []
    for i in range(n):
        t = {k: weighted_choice(rng, v) for k, v in cfg["persona_phan_bo"].items()}
        nu = t.get("gioi_tinh") == "Nữ"
        for _ in range(50):
            ten = f"{rng.choice(HO)} {rng.choice(DEM_NU if nu else DEM_NAM)} {rng.choice(TEN_NU if nu else TEN_NAM)}"
            if ten not in used:
                break
        used.add(ten)
        out.append({"id": f"SV{i + 1:03d}", "ten": ten, **t})
    return out


SYSTEM = (
    "Bạn là nhà nghiên cứu UX người Việt, chuyên tạo persona THỰC TẾ, có mâu thuẫn, "
    "không lý tưởng hoá. Viết tiếng Việt tự nhiên. Chỉ trả về JSON hợp lệ."
)


def _prompt(cfg, batch):
    spec = json.dumps(batch, ensure_ascii=False, indent=1)
    return (
        f"Đề tài nghiên cứu: {cfg['de_tai']}\nBối cảnh: {cfg['boi_canh']}\n\n"
        f"Dưới đây là {len(batch)} sinh viên với đặc điểm đã cố định:\n{spec}\n\n"
        "Với MỖI người, giữ nguyên id và viết thêm (mỗi trường 1-3 câu, cụ thể, có chi tiết đời thường):\n"
        "- boi_canh: hoàn cảnh sống/học hiện tại\n"
        "- thoi_quen: thói quen khi làm đồ án nhóm (công cụ, giờ giấc, cách giao tiếp)\n"
        "- noi_dau: 1-2 khó khăn THẬT liên quan đề tài (có thể người đó chính là nguyên nhân)\n"
        "- dong_co: điều họ thật sự quan tâm (điểm số, bạn bè, thời gian, đi làm...)\n"
        "- cach_noi_chuyen: mô tả giọng điệu khi trả lời khảo sát, khớp 'phong_cach_viet'\n"
        "- cau_cua_mieng: 1 câu nói đặc trưng của họ\n"
        "Các người phải KHÁC nhau rõ rệt. Không phải ai cũng gặp vấn đề nặng; có người thấy bình thường.\n"
        "Mỗi người độc lập: KHÔNG nhắc tới mã SVxxx hay người khác trong danh sách. Không để trống trường nào.\n"
        'Trả về: {"personas": [{"id": "...", "boi_canh": "...", ...}, ...]}'
    )


def _mock(batch):
    def f():
        return json.dumps({"personas": [{
            "id": p["id"],
            "boi_canh": f"[mock] {p['nam_hoc']} {p['nganh']}, {p['hoan_canh'].lower()}.",
            "thoi_quen": "[mock] Hay làm bài vào tối muộn, trao đổi qua Zalo.",
            "noi_dau": "[mock] Có lần phải làm thay phần của bạn sát deadline.",
            "dong_co": "[mock] Muốn qua môn với điểm khá mà không tốn quá nhiều thời gian.",
            "cach_noi_chuyen": f"[mock] {p['phong_cach_viet']}",
            "cau_cua_mieng": "[mock] Thôi làm luôn cho nhanh.",
        } for p in batch]}, ensure_ascii=False)
    return f


def run(cfg, client, P_, n=None, log=print):
    n = n or cfg["so_luong"]["personas"]
    path = P_.personas_jsonl
    done = {p["id"]: p for p in read_jsonl(path)}
    traits = sample_traits(cfg, n, cfg.get("seed", 42))
    todo = [t for t in traits if t["id"] not in done]
    size = int(cfg["so_luong"].get("personas_moi_request", 5))
    log(f"👥 Persona: đã có {len(done)}, cần sinh thêm {len(todo)}")
    try:
        _loop(cfg, client, todo, done, path, size, n, log)
    finally:
        _export(cfg, traits, done, P_)
    return [done[t["id"]] for t in traits if t["id"] in done]


def _export(cfg, traits, done, P_):
    personas = [done[t["id"]] for t in traits if t["id"] in done]
    keys = ["id", "ten"] + list(cfg["persona_phan_bo"].keys()) + FIELDS
    write_csv(P_.personas_csv, keys, [[p.get(k, "") for k in keys] for p in personas])


def _loop(cfg, client, todo, done, path, size, n, log):
    for i in range(0, len(todo), size):
        batch = todo[i:i + size]
        ids = {b["id"] for b in batch}

        def validate(obj):
            arr = obj.get("personas") if isinstance(obj, dict) else obj
            if not isinstance(arr, list):
                raise ValueError("thiếu mảng personas")
            got = {x.get("id"): x for x in arr if isinstance(x, dict)}
            if not ids.issubset(got):
                raise ValueError(f"thiếu id {ids - set(got)}")
            return got

        got, model = client.ask_json(
            [{"role": "system", "content": SYSTEM}, {"role": "user", "content": _prompt(cfg, batch)}],
            validate=validate, mock=_mock(batch))
        for t in batch:
            extra = {k: str(got[t["id"]].get(k, "")) for k in FIELDS}
            rec = {**t, **extra, "model": model}
            append_jsonl(path, rec)
            done[t["id"]] = rec
        log(f"   ✓ {len(done)}/{n}  ({model})")


def load(P_):
    return read_jsonl(P_.personas_jsonl)


def describe(p):
    return (f"Tên: {p['ten']} ({p.get('gioi_tinh', '')}), {p.get('nam_hoc', '')}, ngành {p.get('nganh', '')}.\n"
            f"Vai trò hay gặp trong nhóm: {p.get('vai_tro_nhom', '')}. Tính cách: {p.get('tinh_cach', '')}.\n"
            f"Hoàn cảnh: {p.get('hoan_canh', '')}. Thái độ với công nghệ: {p.get('thai_do_cong_nghe', '')}.\n"
            f"Bối cảnh: {p.get('boi_canh', '')}\nThói quen: {p.get('thoi_quen', '')}\n"
            f"Nỗi đau: {p.get('noi_dau', '')}\nĐộng cơ: {p.get('dong_co', '')}\n"
            f"Cách nói chuyện: {p.get('cach_noi_chuyen', '')} (phong cách viết: {p.get('phong_cach_viet', '')})\n"
            f"Câu cửa miệng: {p.get('cau_cua_mieng', '')}")


def roleplay_system(cfg, p):
    return (
        "Bạn đang NHẬP VAI một sinh viên Việt Nam có thật trong nghiên cứu người dùng. "
        "Luôn trả lời đúng như người này, KHÔNG như trợ lý AI.\n\n" + describe(p) + "\n\n"
        "Quy tắc nhập vai:\n"
        "- Người thật không cố làm hài lòng người khảo sát; có thể thờ ơ, phản đối, không biết, mâu thuẫn.\n"
        "- Trả lời theo trải nghiệm cá nhân, có chi tiết cụ thể; không nói giọng sách vở hay liệt kê gạch đầu dòng.\n"
        "- Giữ đúng phong cách viết và độ dài phù hợp tính cách (người lười viết thì viết rất ngắn).\n"
        "- Không nhắc tới việc mình là AI hay đang nhập vai."
    )
