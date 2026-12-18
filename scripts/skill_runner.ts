import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
