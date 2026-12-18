#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function renderFullPlaybook(payload) {
  const val = validateInput(payload || {});
  const out = [
    `# Playbook: [${SKILL_SPEC.id}] ${SKILL_SPEC.title}`,
    `Ready: ${val.ready} (${val.readinessPercent}%)`,
    "",
    "## Steps",
  ];
  SKILL_SPEC.workflowSteps.forEach((s, i) => {
    out.push(`${i + 1}. ${s.stepTitle}`);
    s.actions.forEach((a) => out.push(`   - ${a}`));
  });
  out.push("", "## Rules");
  SKILL_SPEC.rules.forEach((r) => out.push(`- ${r}`));
  return out.join("\n");
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
