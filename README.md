# Indian Government Exam Photo, Signature & PDF Specifications (2026–2027 Dataset)

Open-source JSON and CSV reference dataset of photo dimensions, signature kilobyte (KB) limits, JFIF DPI requirements, PDF certificate caps, and official university CGPA-to-percentage formulas across major Indian competitive exams.

> **Verify Active Notification:** Exam boards occasionally update portal capture modules (such as live webcam photo capture on SSC and RRB portals alongside 10–20 KB or 30–49 KB JPG signature uploads). Confirm against the current exam bulletin before final submission.

## Master Specification Table & Offline Resizer Links

| Exam / Portal | Photo Size & Pixels | Signature Size & Pixels | DPI / Rule | Direct Offline Resizer |
| :--- | :--- | :--- | :--- | :--- |
| **SSC CGL / CHSL / MTS / GD** | Live Capture *(20–50 KB legacy)* | **10–20 KB** (~6×2 cm) | 200 DPI JPG | [SSC Resizer →](https://fixkb.in/ssc-cgl-photo-signature-resizer/) |
| **UPSC CSE / NDA / CDS (2027)** | **20–200 KB** (350×350–1000×1000) | **20–100 KB** (3-signature sheet) | White BG JPG | [UPSC Resizer →](https://fixkb.in/upsc-photo-signature-resizer/) |
| **IBPS & SBI PO / Clerk / SO** | **20–50 KB** (200×230 px) | **10–20 KB** (140×60 px) | 200 DPI JPG | [IBPS / SBI Resizer →](https://fixkb.in/ibps-sbi-photo-signature-resizer/) |
| **NTA NEET UG / JEE Main / CUET** | **10–200 KB** (3.5×4.5 + 4×6) | **4–30 KB** (3.5×1.5 cm) | Name & DOP Slate | [NEET / JEE Resizer →](https://fixkb.in/neet-jee-photo-signature-resizer/) |
| **RRB NTPC / ALP / Group D** | Live Capture *(20–50 KB)* | **30–49 KB** (140×60 px) | Strict 30–49 KB | [RRB Resizer →](https://fixkb.in/rrb-railway-photo-signature-resizer/) |
| **GATE & IIT JAM** | **5–200 KB** (480×640, 3:4) | **5–80 KB** (360×120 px) | 3:4 Aspect Ratio | [GATE Resizer →](https://fixkb.in/gate-photo-signature-resizer/) |
| **State PSCs (UPPSC, BPSC, TNPSC)** | **20–50 KB** (3.5×4.5 cm) | **10–30 KB** (3.5×1.5 cm) | OTR Compliant | [State PSC Resizer →](https://fixkb.in/state-psc-photo-signature-resizer/) |
| **PAN Card (Protean / UTIITSL)** | **<50 KB** (213×213 @ 300 DPI) | **<50 KB** (400×200 @ 600 DPI) | 300 / 600 DPI | [PAN Resizer →](https://fixkb.in/pan-card-photo-signature-resizer/) |

## Companion Offline PDF, KYC & Academic Tools
- **Certificate PDF Compression:** [Compress PDF < 100 KB](https://fixkb.in/compress-pdf-100kb/) | [Compress PDF < 200 KB](https://fixkb.in/compress-pdf-200kb/) | [Compress PDF < 300 KB](https://fixkb.in/compress-pdf-300kb/)
- **KYC Privacy & Document Tools:** [Local Aadhaar Masking Tool](https://fixkb.in/aadhaar-masking-tool/) | [Unlock Password-Protected PDF](https://fixkb.in/unlock-pdf-password/) | [Merge Marksheet PDFs](https://fixkb.in/merge-pdf-documents/) | [4×6 Passport Photo Sheet](https://fixkb.in/passport-photo-maker/)
- **University CGPA & Hindi Typing:** [CGPA to Percentage Hub](https://fixkb.in/cgpa-to-percentage-calculator/) | [VTU CGPA](https://fixkb.in/vtu-cgpa-to-percentage/) | [Anna University CGPA](https://fixkb.in/anna-university-cgpa-to-percentage/) | [CBSE CGPA](https://fixkb.in/cbse-cgpa-to-percentage/) | [KrutiDev 010 to Unicode](https://fixkb.in/krutidev-to-unicode-converter/)

## Validate Dataset Locally
```bash
python3 scripts/validate_specs.py
```

## License
MIT License
