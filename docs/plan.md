# Ten-day execution plan

Prioritize one reproducible experiment over expanding the architecture. If working in a team, split circuit capture, automation, and physical design plus paper review. Change one versioned configuration at a time. Cross-check another member's plots every evening.

| Day | Work | Exit evidence |
|---|---|---|
| 1 | Start the container, record image and PDK, run the numerical tests, logic checks and four-variant nominal set. Read papers 1–3. | Logs and repeatable run folder. Resolve model errors first. |
| 2 | Capture 6T and 8T in Xschem from pin map. Verify sizing, body ties, write 1 and 0, reads and hold. | Two netlists, marked timing plots, passing samples. |
| 3 | Reproduce hold/read butterfly and both leakage states. Hand-check one square and one energy integral. Start layout if a teammate is free. | State table, units, bias conditions and numerical check. |
| 4 | Run nine-design screen and matched sizing controls. Freeze the four main variants. | Leakage versus delay and read stability, including penalties. |
| 5 | Compare independent-column gates and Icarus truth table. Confirm 00, 01, 10 and 11. | 16 baseline near-memory SPICE rows across 6T and 8T and eight more per tuned variant. |
| 6 | Verify shared RBL on 8T and 8T_PL. Run sweep, loads and refinement. Review any failures first. | Encoded AND and true OR traces, summary and signed gains. |
| 7 | Rerun nominal from a fresh folder. Freeze the Git commit and export five figures or tables. | Day-7 review with commands, revision, raw trace, SNM, truth table, energy and limitations. |
| 8 | Complete layouts where feasible. DRC, extraction and LVS on each. | Logs, pitch and unfinished checks. Prefer one verified layout over two unchecked claims. |
| 9 | Compare extracted runs if possible. Finish paper matrix, report and slides. | Each plotted point references a CSV row and version. |
| 10 | Rehearse and reproduce one gate and one read margin live. Tag the release. | Final archive, report PDF, slides, demo fallback and viva answers. |

If schedule slips, keep the nominal four variants and TT hot plus SS low/hot on day 7. Show any omitted points explicitly. Stop adding new cell topologies. Do not represent unrun cases as passes.

## Report and demonstration

Use the research question and hypotheses first. Follow with the literature gap, schematics, reproducibility, metric definitions, paired results, shared-bitline limits, physical evidence, threats to validity and conclusion. One possible nine-slide sequence is problem, cell comparison, test conditions, stability, leakage controls, gates, shared read port, corner exceptions and conclusion. Show an actual failed hypothesis alongside a successful one.

For an edge-AI illustration, AND can mask binary activations and OR can combine event flags. Demonstrate the masks 1010 and 1100 giving 1000 and 1110. This maps four one-bit cases and supplies no network accuracy, throughput or inference-energy evidence. A future extension would tally bit-pair frequencies on a declared workload and include data transport, encoding, accumulation and control.

## Viva prompts

- **Why can 8T improve read stability?** Its storage node controls a gate. The selected 6T low node directly fights the charged bitline. Residual 8T capacitive coupling still exists.
- **Where did leakage fall?** Compare 8T_P, 8T_L and the matched 6T_P. The pull-up change explains most of the nominal reduction.
- **Why is 8T read 0 delay missing?** No discharge occurs. The high level must remain valid through the sensing deadline.
- **Is the logic in memory?** Independent decoded reads followed by a gate are near-memory. In the shared case the selected stacks combine currents on RBL before sensing.
- **Why might the energy ranking change?** A differential small-swing 6T receiver, large columns, leakage from unselected rows, data bias and complement generation can change total energy.
- **Does the study prove robustness?** It demonstrates specified deterministic cases. Mismatch, extracted wiring, minimum voltage, yield and silicon validation remain open.
