<#
.SYNOPSIS
PowerShell runner for standalone skill repository ent-tnhh-1tv-incorporation.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ent-tnhh-1tv-incorporation'
)

$ErrorActionPreference = 'Stop'
$SkillId = '001'
$SkillSlug = 'ent-tnhh-1tv-incorporation'
$RepoUrl = 'https://github.com/vbc-official/ent-tnhh-1tv-incorporation.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin Chủ sở hữu'; Detail = 'CCCD/Hộ chiếu (nếu là cá nhân) hoặc Giấy chứng nhận ĐKDN, quyết định cử người đại diện (nếu là tổ chức).' },
    @{ Field = 'Tên công ty dự kiến'; Detail = 'Tên tiếng Việt (Công ty TNHH + Tên riêng), tên tiếng nước ngoài và tên viết tắt (nếu có) để tra cứu trùng lặp.' },
    @{ Field = 'Địa chỉ trụ sở chính'; Detail = 'Số nhà, đường, phường/xã, tỉnh/thành phố theo địa giới hành chính hiện hành (không dùng chung cư chỉ để ở).' },
    @{ Field = 'Ngành nghề & Vốn điều lệ'; Detail = 'Danh sách ngành nghề dự kiến kinh doanh, mức vốn điều lệ đăng ký và thông tin Người đại diện theo pháp luật.' }
)
$Checklist = @(
    'Giấy đề nghị đăng ký doanh nghiệp Công ty TNHH Một thành viên hoàn chỉnh.',
    'Dự thảo Điều lệ Công ty TNHH Một thành viên chuẩn Luật Doanh nghiệp.',
    'Bộ hồ sơ ủy quyền, bản sao giấy tờ pháp lý cá nhân/tổ chức hợp lệ.',
    'Checklist các việc cần làm trong 30-90 ngày sau khi nhận Giấy chứng nhận ĐKDN.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Thành lập Công ty TNHH Một thành viên'
            Category = 'Pháp lý Doanh nghiệp & Đăng ký Kinh doanh'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
