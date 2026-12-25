# Literature review and reading matrix

This is a focused review based on publication records, abstracts and available paper text. Follow each DOI to verify detailed experimental conditions before quoting a paper. No cross-process numerical comparison is used.

## Read stability and variability

The butterfly method provides a voltage measure of the storage cell's tolerance to opposing noise [1]. Read access changes the transfer curves in a 6T topology. The N-curve literature [2] explains why a static voltage alone leaves important questions about current drive and writing unanswered. Variability work [3,4] makes a second distinction between a nominal margin and its distribution across manufactured cells. Accordingly, this study pairs DC extraction with opposite writes, read disturbance and timing. Selected global corners leave local mismatch unresolved.

| ID | Paper | What to extract or challenge |
|---|---|---|
| 1 | [Static-noise margin analysis of MOS SRAM cells](https://doi.org/10.1109/JSSC.1987.1052809) | Define the maximum square and use the smaller lobe. |
| 2 | [Read stability and write-ability analysis of SRAM cells for nanometer technologies](https://doi.org/10.1109/JSSC.2006.883344) | Distinguish voltage, current and write metrics. |
| 3 | [Static noise margin variation for sub-threshold SRAM in 65-nm CMOS](https://doi.org/10.1109/JSSC.2006.873215) | Identify parameters dominating variability. Avoid transferring low-voltage values to SKY130. |
| 4 | [Impact of intrinsic parameter fluctuations in decanano MOSFETs on yield and functionality of SRAM cells](https://doi.org/10.1016/j.sse.2004.09.005) | Explain why the corner pass count cannot be treated as yield. |

## Topology and leakage

A buffered read removes the direct read access path to the storage nodes [5,6]. At array scale, sensing offsets, data-dependent leakage and peripheral controls still matter. Alternative 10T approaches use feedback shaping or differential sensing [7,8]. They illustrate why transistor count alone predicts neither noise tolerance nor area. Standby supply reduction [9] introduces a retention constraint. Our fixed-supply experiment instead isolates device geometry, while retaining a matched 6T control. A separate supply sweep could investigate retention and wake energy.

| ID | Paper | Design relevance |
|---|---|---|
| 5 | [An 8T-SRAM for variability tolerance and low-voltage operation in high-performance caches](https://doi.org/10.1109/JSSC.2007.917509) | Compare cell read isolation with subarray requirements. |
| 6 | [A 256 kb 65 nm 8T subthreshold SRAM employing sense-amplifier redundancy](https://doi.org/10.1109/JSSC.2007.908005) | Track sensing and assist circuits separately. |
| 7 | [A 160 mV robust Schmitt trigger based subthreshold SRAM](https://doi.org/10.1109/JSSC.2007.897148) | Contrast modified feedback with read isolation. |
| 8 | [A 32kb 10T subthreshold SRAM array with bit-interleaving and differential read scheme in 90nm CMOS](https://doi.org/10.1109/ISSCC.2008.4523220) | Identify protection and readout overhead beyond the bit-cell. |
| 9 | [SRAM leakage suppression by minimizing standby supply voltage](https://doi.org/10.1109/ISQED.2004.1283650) | Separate retention-voltage optimization from constant-VDD sizing. |

## Computation and inference

Logic-in-memory designs differ in which part of the electrical path combines operands [10,11]. A conventional 6T cell can participate in specialized compute circuits, but that requires its own disturb and sensing analysis. The reference here reads two independent columns. Only the shared read-port experiment combines operands before sensing. Architecture studies [12–15] add scheduling, data layout, arithmetic or mixed-signal conversion. A lower energy for one bit operation is useful evidence for a primitive. It does not determine inference performance.

| ID | Paper | Design relevance |
|---|---|---|
| 10 | [A 28 nm configurable memory (TCAM/BCAM/SRAM) using push-rule 6T bit cell enabling logic-in-memory](https://doi.org/10.1109/JSSC.2016.2515510) | Compare 6T array-level logic to our baseline. |
| 11 | [X-SRAM, enabling in-memory Boolean computations in CMOS static random access memories](https://doi.org/10.1109/TCSI.2018.2848999) | Track operand polarity, read ports, sensing and writeback. |
| 12 | [Compute Caches](https://doi.org/10.1109/HPCA.2017.21) | Record which operations use bitlines and what surrounding machinery is required. |
| 13 | [Neural Cache, bit-serial in-cache acceleration of deep neural networks](https://doi.org/10.1109/MM.2019.2908101) | Account for data placement and bit-serial sequencing. |
| 14 | [An energy-efficient VLSI architecture for pattern recognition via deep embedding of computation in SRAM](https://doi.org/10.1109/ICASSP.2014.6855225) | Link local compute to a defined workload and accuracy metric. |
| 15 | [A 64-tile 2.4-Mb in-memory-computing CNN accelerator employing charge-domain compute](https://doi.org/10.1109/JSSC.2019.2899730) | Distinguish charge-domain accelerator metrics from one-bit Boolean energy. |

**Research contribution to defend.** A reproducible within-PDK comparison separates storage sizing, read isolation, and the location of operand combination. The design is an engineering evaluation of established techniques. A novelty claim for the topology would require more evidence.

For the report, import each DOI into Zotero. Add process, device counts, voltages, measurement boundary, simulation or silicon, operating conditions, assist circuitry, reported limitations and page references. Cross-check titles against publisher records before submission.
