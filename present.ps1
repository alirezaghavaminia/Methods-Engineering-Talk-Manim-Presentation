# .\present.ps1 1      session 1 (slides 1-14)
# .\present.ps1 2      session 2 (slides 15-30)
# .\present.ps1 all    everything
# .\present.ps1 html   one HTML file, talk.html (press S for speaker view) Unblock-File .\present.ps1, .\render.ps1   or powershell -ExecutionPolicy Bypass -File .\present.ps1 html
param([string]$What = "all")
$one = "S01_Title S02_PartFailure S03_AmineLoop S04_TwoPumps S05_Rewind S06_HandOffs S07_PartCauses S08_Apollo S09_RealityChart S10_Solutions S11_WhenRCA S12_PartProtection S13_SixPatterns S14_Records".Split(" ")
$two = "S15_SevenQuestions S16_FailureModes S17_PFCurve S18_Decision S19_Standby S20_CannotSee S21_PartOurs S22_SameGap S23_Methods S24_Loop S25_Replay S26_Asks S27_Takeaways S28_Close S29_Appendix S30_References".Split(" ")
$all = $one + $two
if ($What -eq "1") { manim-slides present --show-info-window $one }
elseif ($What -eq "2") { manim-slides present --show-info-window $two }
elseif ($What -eq "html") { manim-slides convert --offline -cauto_slide_stoppable=false $all talk.html }
else { manim-slides present --show-info-window $all }
