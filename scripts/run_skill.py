#!/usr/bin/env python3
"""Python runner and input validator for ent-tnhh-1tv-incorporation."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "001",
  "slug": "ent-tnhh-1tv-incorporation",
  "title": "Thành lập Công ty TNHH Một thành viên",
  "description": "Hướng dẫn lập hồ sơ, kiểm tra điều kiện tên, trụ sở, ngành nghề, vốn điều lệ và nộp đăng ký thành lập Công ty TNHH Một thành viên trực tuyến qua Cổng thông tin quốc gia về đăng ký doanh nghiệp.",
  "category": "Pháp lý Doanh nghiệp & Đăng ký Kinh doanh",
  "language": "vi",
  "nd30Compliant": true,
  "inputsRequired": [
    {
      "field": "Thông tin Chủ sở hữu",
      "detail": "CCCD/Hộ chiếu (nếu là cá nhân) hoặc Giấy chứng nhận ĐKDN, quyết định cử người đại diện (nếu là tổ chức)."
    },
    {
      "field": "Tên công ty dự kiến",
      "detail": "Tên tiếng Việt (Công ty TNHH + Tên riêng), tên tiếng nước ngoài và tên viết tắt (nếu có) để tra cứu trùng lặp."
    },
    {
      "field": "Địa chỉ trụ sở chính",
      "detail": "Số nhà, đường, phường/xã, tỉnh/thành phố theo địa giới hành chính hiện hành (không dùng chung cư chỉ để ở)."
    },
    {
      "field": "Ngành nghề & Vốn điều lệ",
      "detail": "Danh sách ngành nghề dự kiến kinh doanh, mức vốn điều lệ đăng ký và thông tin Người đại diện theo pháp luật."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra điều kiện tên, trụ sở và tư cách chủ sở hữu",
      "actions": [
        "Tra cứu tên dự kiến trên Cổng thông tin quốc gia về đăng ký doanh nghiệp để loại trừ tên trùng hoặc gây nhầm lẫn.",
        "Xác minh địa chỉ trụ sở không thuộc căn hộ chung cư có mục đích chỉ để ở hoặc nhà tập thể không có chức năng thương mại.",
        "Kiểm tra chủ sở hữu và Người đại diện theo pháp luật không thuộc đối tượng bị cấm thành lập, quản lý doanh nghiệp tại Điều 17 Luật Doanh nghiệp."
      ]
    },
    {
      "stepTitle": "Chuẩn hóa ngành nghề VSIC và vốn điều lệ",
      "actions": [
        "Áp mã ngành kinh tế cấp 4 theo Quyết định 27/2018/QĐ-TTg, ghi chú rõ ngành nghề kinh doanh có điều kiện (nếu có).",
        "Xác định mức vốn điều lệ phù hợp với quy mô hoạt động và kiểm tra yêu cầu vốn pháp định đối với các ngành nghề đặc thù."
      ]
    },
    {
      "stepTitle": "Soạn thảo bộ hồ sơ đăng ký thành lập",
      "actions": [
        "Lập Giấy đề nghị đăng ký doanh nghiệp Công ty TNHH Một thành viên theo mẫu quy định.",
        "Soạn thảo Điều lệ công ty phù hợp với cơ cấu quản trị của chủ sở hữu là cá nhân hoặc tổ chức.",
        "Lập Danh sách người đại diện theo ủy quyền (nếu chủ sở hữu là tổ chức) và Văn bản ủy quyền nộp hồ sơ (nếu thuê dịch vụ)."
      ]
    },
    {
      "stepTitle": "Nộp hồ sơ trực tuyến và theo dõi xử lý",
      "actions": [
        "Tạo hồ sơ trên Cổng thông tin quốc gia về đăng ký doanh nghiệp bằng tài khoản VNeID định danh mức 2 hoặc chữ ký số.",
        "Nộp lệ phí/công bố nội dung đăng ký doanh nghiệp và theo dõi thông báo sửa đổi, bổ sung (nếu có) trong 3 ngày làm việc."
      ]
    },
    {
      "stepTitle": "Hoàn tất thủ tục sau thành lập (Post-licensing)",
      "actions": [
        "Khắc dấu pháp nhân, treo biển hiệu tại trụ sở chính và mở tài khoản ngân hàng doanh nghiệp.",
        "Mua chữ ký số (Token), đăng ký hóa đơn điện tử, nộp tờ khai lệ phí môn bài (nếu thuộc diện phải nộp) và góp đủ vốn trong 90 ngày."
      ]
    }
  ],
  "rules": [
    "Thời hạn góp vốn điều lệ: Chủ sở hữu phải góp đủ và đúng loại tài sản đã cam kết trong vòng 90 ngày kể từ ngày được cấp Giấy chứng nhận ĐKDN.",
    "Thời gian giải quyết hồ sơ tại Phòng Đăng ký kinh doanh: 03 ngày làm việc kể từ ngày nhận đủ hồ sơ hợp lệ.",
    "Quy tắc đặt tên: Công ty trách nhiệm hữu hạn + Tên riêng (hoặc Công ty TNHH + Tên riêng), không trùng và không gây nhầm lẫn trên toàn quốc."
  ],
  "pitfalls": [
    "Đặt trụ sở tại căn hộ chung cư chỉ có chức năng để ở dẫn đến bị từ chối hồ sơ hoặc khóa mã số thuế khi cơ quan thuế kiểm tra.",
    "Quên góp vốn đủ trong thời hạn 90 ngày hoặc góp vốn bằng tiền mặt thay vì chuyển khoản đối với giao dịch góp vốn của tổ chức.",
    "Chưa treo biển hiệu công ty tại trụ sở chính ngay sau khi có mã số thuế dẫn đến bị cơ quan thuế xác minh không hoạt động tại địa chỉ."
  ],
  "checklist": [
    "Giấy đề nghị đăng ký doanh nghiệp Công ty TNHH Một thành viên hoàn chỉnh.",
    "Dự thảo Điều lệ Công ty TNHH Một thành viên chuẩn Luật Doanh nghiệp.",
    "Bộ hồ sơ ủy quyền, bản sao giấy tờ pháp lý cá nhân/tổ chức hợp lệ.",
    "Checklist các việc cần làm trong 30-90 ngày sau khi nhận Giấy chứng nhận ĐKDN."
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


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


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
