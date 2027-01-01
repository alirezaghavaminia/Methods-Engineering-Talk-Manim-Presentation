# Render every slide.  Usage:  .\render.ps1        (low quality)
#                              .\render.ps1 h      (high quality, final)
#                              .\render.ps1 l 7    (only slide 7)
param([string]$Quality = "l", [int]$Only = 0)
$slides = @(
    @("s01_title.py", "S01_Title"),
    @("s02_section_failure.py", "S02_PartFailure"),
    @("s03_amine_loop.py", "S03_AmineLoop"),
    @("s04_two_pumps.py", "S04_TwoPumps"),
    @("s05_rewind.py", "S05_Rewind"),
    @("s06_handoffs.py", "S06_HandOffs"),
    @("s07_section_causes.py", "S07_PartCauses"),
    @("s08_apollo.py", "S08_Apollo"),
    @("s09_reality_chart.py", "S09_RealityChart"),
    @("s10_solutions.py", "S10_Solutions"),
    @("s11_when_rca.py", "S11_WhenRCA"),
    @("s12_section_protection.py", "S12_PartProtection"),
    @("s13_six_patterns.py", "S13_SixPatterns"),
    @("s14_records.py", "S14_Records"),
    @("s15_seven_questions.py", "S15_SevenQuestions"),
    @("s16_failure_modes.py", "S16_FailureModes"),
    @("s17_pf_curve.py", "S17_PFCurve"),
    @("s18_decision_diagram.py", "S18_Decision"),
    @("s19_standby_test.py", "S19_Standby"),
    @("s20_cannot_see.py", "S20_CannotSee"),
    @("s21_section_our_part.py", "S21_PartOurs"),
    @("s22_same_gap.py", "S22_SameGap"),
    @("s23_methods.py", "S23_Methods"),
    @("s24_loop.py", "S24_Loop"),
    @("s25_replay.py", "S25_Replay"),
    @("s26_asks.py", "S26_Asks"),
    @("s27_takeaways.py", "S27_Takeaways"),
    @("s28_close.py", "S28_Close"),
    @("s29_appendix.py", "S29_Appendix"),
    @("s30_references.py", "S30_References")
)
$i = 0
foreach ($s in $slides) {
    $i++
    if ($Only -ne 0 -and $i -ne $Only) { continue }
    manim-slides render --quality $Quality $s[0] $s[1]
    if ($LASTEXITCODE -ne 0) { Write-Host "Failed: $($s[0])"; exit 1 }
}
