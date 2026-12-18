#!/usr/bin/env python3
"""Python runner and input validator for fnb-banquet-mice-event-contract."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "318",
  "slug": "fnb-banquet-mice-event-contract",
  "title": "Lập báo giá và hợp đồng tổ chức Tiệc, Hội nghị (Banquet & MICE)",
  "description": "Xây dựng bộ báo giá chuyên nghiệp (Banquet Proposal), bảng phân bổ công năng phòng tiệc (BEO - Banquet Event Order) và hợp đồng tổ chức sự kiện/tiệc cưới/hội nghị MICE chặt chẽ về đặt cọc, chốt số lượng khách (Guarantee Pax) và điều khoản hủy/phát sinh.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin sự kiện & số lượng khách",
      "detail": "Loại sự kiện (Hội nghị, Gala, Tiệc cưới), ngày giờ tổ chức, số lượng khách dự kiến và số lượng tối thiểu cam kết."
    },
    {
      "field": "Yêu cầu thực đơn & đồ uống",
      "detail": "Hình thức tiệc (Set Menu, Buffet, Tea-break), các gói đồ uống (bia/nước ngọt tính theo gói hay theo tiêu thụ thực tế) và yêu cầu ăn chay/dị ứng."
    },
    {
      "field": "Yêu cầu sảnh & kỹ thuật (AV)",
      "detail": "Kiểu sắp xếp bàn ghế, màn hình LED/máy chiếu, âm thanh, ánh sáng, sân khấu, backdrop và thời gian set-up trước giờ G."
    },
    {
      "field": "Chính sách giá & đặt cọc",
      "detail": "Đơn giá thuê sảnh, đơn giá thực đơn/bàn, thuế VAT, phí phục vụ (Service Charge) và tiến độ thanh toán."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Lập Báo giá chuyên nghiệp (Banquet Proposal) theo nhiều lựa chọn gói",
      "actions": [
        "Thiết kế báo giá gồm 2-3 gói thực đơn/dịch vụ (Tiêu chuẩn, Cao cấp, VIP) kèm danh sách tiện ích đi kèm miễn phí (âm thanh cơ bản, màn chiếu, hoa tươi bàn tiệc, bảng chỉ dẫn).",
        "Nêu rõ đơn giá chưa/đã bao gồm Thuế GTGT (VAT) và Phí phục vụ (Service Charge 5% nếu có), cùng thời hạn hiệu lực của báo giá."
      ]
    },
    {
      "stepTitle": "Soạn thảo Hợp đồng dịch vụ Tiệc/Hội nghị chặt chẽ về tài chính",
      "actions": [
        "Quy định lộ trình thanh toán 3 đợt: Đợt 1 (Đặt cọc giữ sảnh 30-50% khi ký hợp đồng), Đợt 2 (Tạm ứng thêm đạt 70-80% trước ngày tổ chức 7-10 ngày), Đợt 3 (Quyết toán phần còn lại và phát sinh ngay sau khi kết thúc tiệc hoặc trong 3-5 ngày đối với doanh nghiệp có công nợ).",
        "Đưa vào điều khoản Chốt số lượng khách đảm bảo (Minimum Guarantee - MG) trước ngày diễn ra 3-5 ngày; nếu khách đến ít hơn MG vẫn thanh toán theo MG, nếu tăng thêm (trong ngưỡng dự phòng 5-10%) sẽ tính theo thực tế."
      ]
    },
    {
      "stepTitle": "Thiết lập điều khoản Hủy, Dời ngày và Phí mang đồ ngoài (Corkage Fee)",
      "actions": [
        "Quy định bậc thang phạt hủy hợp đồng theo mốc thời gian (ví dụ: hủy trước 30 ngày mất 30% cọc, trước 15 ngày mất 50%, trong vòng 7 ngày trước tiệc thanh toán 80-100% giá trị hợp đồng).",
        "Ghi rõ quy định về phí phục vụ khi khách tự mang rượu/đồ uống ngoài (Corkage Fee), phí thuê nhà cung cấp trang trí/âm thanh bên ngoài và trách nhiệm đền bù nếu làm hư hỏng cơ sở vật chất."
      ]
    },
    {
      "stepTitle": "Phát hành Phiếu lệnh tổ chức tiệc nội bộ (BEO - Banquet Event Order)",
      "actions": [
        "Chuyển toàn bộ thông tin đã ký kết thành phiếu BEO chi tiết trước ngày tổ chức tối thiểu 3-5 ngày và họp phổ biến (BEO Meeting) cho Bếp, Bar, Phục vụ, Kỹ thuật, Bảo vệ.",
        "Ghi chính xác timeline từng phút trên BEO: giờ mở cửa sảnh đón khách, giờ tea-break, giờ lên từng món ăn, giờ phát biểu và giờ dọn dẹp."
      ]
    },
    {
      "stepTitle": "Nghiệm thu hiện trường và quyết toán sau sự kiện",
      "actions": [
        "Kiểm đếm vỏ chai/lon đồ uống (nếu tính theo thực tế sử dụng) và xác nhận số bàn phát sinh ngay tại sảnh với đại diện khách hàng có chữ ký biên bản.",
        "Xuất hóa đơn GTGT và gửi thư cảm ơn kèm khảo sát mức độ hài lòng trong vòng 48 giờ sau sự kiện."
      ]
    }
  ],
  "rules": [
    "Quy tắc Chốt số lượng đảm bảo (Minimum Guarantee): Chốt cứng trước sự kiện 72 giờ (3 ngày) để Bếp nhập nguyên liệu; chuẩn bị dự phòng thêm 5% số suất ăn để ứng phó khách phát sinh đột xuất.",
    "Tổng giá trị thanh toán tiệc = (Số lượng thực tế hoặc MG x Đơn giá trọn gói) + Chi phí phát sinh (đồ uống ngoài gói, giờ thuê sảnh quá giờ, kỹ thuật thêm) + Service Charge (nếu có) + VAT.",
    "Quy tắc giữ sảnh (Option Hold): Chỉ giữ sảnh tạm thời (Tentative) tối đa 3-5 ngày; quá hạn không đặt cọc sẽ tự động giải phóng lịch cho khách khác."
  ],
  "pitfalls": [
    "Không quy định mốc thời gian chốt số lượng khách tối thiểu (MG), dẫn đến sáng ngày tổ chức khách báo giảm 30% số bàn trong khi bếp đã nhập và sơ chế hết hải sản.",
    "Không làm rõ trong báo giá về phí ngoài giờ (Overtime Charge) nếu tiệc kéo dài quá 22h00 hoặc giờ setup sớm từ đêm hôm trước.",
    "Quên kiểm đếm vỏ đồ uống và ký biên bản xác nhận phát sinh ngay tại chỗ với trưởng đoàn của khách, dẫn đến tranh cãi khi xuất hóa đơn quyết toán."
  ],
  "checklist": [
    "Mẫu Báo giá tổ chức Tiệc & Hội nghị (Banquet & MICE Proposal) chuyên nghiệp.",
    "Mẫu Hợp đồng tổ chức Tiệc/Sự kiện đầy đủ điều khoản Đặt cọc, Minimum Guarantee, Hủy hợp đồng và Corkage Fee.",
    "Mẫu Phiếu lệnh tổ chức tiệc (BEO - Banquet Event Order) dùng để điều phối nội bộ Bếp - Phục vụ - Kỹ thuật.",
    "Biên bản nghiệm thu dịch vụ và xác nhận chi phí phát sinh tại hiện trường."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
