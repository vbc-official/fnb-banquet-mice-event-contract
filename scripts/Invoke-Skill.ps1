<#
.SYNOPSIS
PowerShell runner for standalone skill repository fnb-banquet-mice-event-contract.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/fnb-banquet-mice-event-contract'
)

$ErrorActionPreference = 'Stop'
$SkillId = '318'
$SkillSlug = 'fnb-banquet-mice-event-contract'
$RepoUrl = 'https://github.com/vbc-official/fnb-banquet-mice-event-contract.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin sự kiện & số lượng khách'; Detail = 'Loại sự kiện (Hội nghị, Gala, Tiệc cưới), ngày giờ tổ chức, số lượng khách dự kiến và số lượng tối thiểu cam kết.' },
    @{ Field = 'Yêu cầu thực đơn & đồ uống'; Detail = 'Hình thức tiệc (Set Menu, Buffet, Tea-break), các gói đồ uống (bia/nước ngọt tính theo gói hay theo tiêu thụ thực tế) và yêu cầu ăn chay/dị ứng.' },
    @{ Field = 'Yêu cầu sảnh & kỹ thuật (AV)'; Detail = 'Kiểu sắp xếp bàn ghế, màn hình LED/máy chiếu, âm thanh, ánh sáng, sân khấu, backdrop và thời gian set-up trước giờ G.' },
    @{ Field = 'Chính sách giá & đặt cọc'; Detail = 'Đơn giá thuê sảnh, đơn giá thực đơn/bàn, thuế VAT, phí phục vụ (Service Charge) và tiến độ thanh toán.' }
)
$Checklist = @(
    'Mẫu Báo giá tổ chức Tiệc & Hội nghị (Banquet & MICE Proposal) chuyên nghiệp.',
    'Mẫu Hợp đồng tổ chức Tiệc/Sự kiện đầy đủ điều khoản Đặt cọc, Minimum Guarantee, Hủy hợp đồng và Corkage Fee.',
    'Mẫu Phiếu lệnh tổ chức tiệc (BEO - Banquet Event Order) dùng để điều phối nội bộ Bếp - Phục vụ - Kỹ thuật.',
    'Biên bản nghiệm thu dịch vụ và xác nhận chi phí phát sinh tại hiện trường.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Lập báo giá và hợp đồng tổ chức Tiệc, Hội nghị (Banquet & MICE)'
            Category = 'F&B, Nhà hàng, Khách sạn & Du lịch'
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
