#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="001"
SKILL_SLUG="ent-tnhh-1tv-incorporation"
REPO_URL="https://github.com/vbc-official/ent-tnhh-1tv-incorporation.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin Chủ sở hữu" "CCCD/Hộ chiếu (nếu là cá nhân) hoặc Giấy chứng nhận ĐKDN, quyết định cử người đại diện (nếu là tổ chức)."
  printf '  - %s: %s\n' "Tên công ty dự kiến" "Tên tiếng Việt (Công ty TNHH + Tên riêng), tên tiếng nước ngoài và tên viết tắt (nếu có) để tra cứu trùng lặp."
  printf '  - %s: %s\n' "Địa chỉ trụ sở chính" "Số nhà, đường, phường/xã, tỉnh/thành phố theo địa giới hành chính hiện hành (không dùng chung cư chỉ để ở)."
  printf '  - %s: %s\n' "Ngành nghề & Vốn điều lệ" "Danh sách ngành nghề dự kiến kinh doanh, mức vốn điều lệ đăng ký và thông tin Người đại diện theo pháp luật."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Giấy đề nghị đăng ký doanh nghiệp Công ty TNHH Một thành viên hoàn chỉnh."
  printf '%s\n' "2. [ ] Dự thảo Điều lệ Công ty TNHH Một thành viên chuẩn Luật Doanh nghiệp."
  printf '%s\n' "3. [ ] Bộ hồ sơ ủy quyền, bản sao giấy tờ pháp lý cá nhân/tổ chức hợp lệ."
  printf '%s\n' "4. [ ] Checklist các việc cần làm trong 30-90 ngày sau khi nhận Giấy chứng nhận ĐKDN."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
