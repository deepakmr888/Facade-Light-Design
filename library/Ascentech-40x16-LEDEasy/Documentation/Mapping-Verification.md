# 40 × 16 mapping verification

The user approved a separate40-column ×16-row layout. Native Sculpt created two one-way(row)40×8 rectangles, top-left, with no mirroring. The first begins at the top-left grid point; the second begins exactly eight grid rows below. After saving and reopening, Sculpt shows640total pixels:320in logical section1,320in section2, sections3/4empty. W40/H16 is also shown in Design. Circle Duplicate and Line Duplicate are unchecked.

The logical route runs left-to-right within each row. It is a software numbering choice, not a physical wiring or controller-port allocation. Module Set was investigated in the earlier project; the supported Sculpt Add rectangle method is the verified method used here.

| Performed check | Result |
|---|---|
| Native base saved and reopened | PASS |
| 40columns,16rows,640total | PASS |
| One complete row at a time | PASS: all16rows observed independently, exactly40lit cells per captured row |
| No missing expected display positions | PASS: union of row masks covers all640cells |
| All cells together | PASS: all640cells lit in the corrected all-on recording |
| One point across the40columns | PASS: all40positions observed across targeted diagnostic captures |
| Eight-column strip bands | PASS:8cells per row,128total, with movement across all40columns |
|80individual strips tested separately | NOT TESTED:80strip groups are documented as the Cartesian product of the independently checked16rows and five8-cell sections |
| Physical wiring/controller capacity | NOT TESTED |

`Logical-Pixel-Schedule.csv` contains640unique display coordinates and derived logical IDs, native section/local numbering,80strip identities and section numbering. This is documentation derived from native authoring geometry, not a decoded proprietary address table. No overlap is expected between the two non-overlapping rectangles; native counts and full diagnostic coverage agree. Physical addresses have not been verified.

The all-on generator's initial moving-column trial failed and was replaced using native Color Process. The native seek field can reject boundary values or leave a stale first-frame view. Those captures were retained but excluded from passed assertions. Live playback confirms the all-on fill; the moving-point source retains two40-frame cycles so the first column can also be checked at an interior frame41. Earlier diagnostic attempts and backups remain available.

At the supplied strip specification,640logical cells ×6physical LEDs means3840physical LEDs:80one-metre strips, five per row, about5mwide. Vertical spacing remains unspecified. The native ST4K template label is not compatibility evidence. IC, RGB/RGBW capability, power, actual ports and physical viewing-distance readability remain unverified.

Evidence: `Verification/Foundation-Gate.json`, genuine `Verification/evidence/mapping-reopened-40x16.png`, the diagnostic screenshots and their uninterrupted native playback records. The91previous YME sources were hash-checked unchanged at this gate. No controller export was generated.
