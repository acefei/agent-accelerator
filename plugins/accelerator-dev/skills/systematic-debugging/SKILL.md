---
name: systematic-debugging
description: Find root cause before changes. Use for kernel, Xen, KVM, VMware, Windows, and other host or guest crashes, hangs, performance regressions, or unexpected behavior.
license: MIT
metadata:
  author: Fei Su (adapted from Jesse Vincent) <1448772+acefei@users.noreply.github.com>
  tags: debugging
---

# systematic system debugging

## Purpose

Evidence first. No production change without a supported mechanism and rollback.

## Prerequisites

- Ask impact, privilege, and change window. Preserve logs and dumps before cleanup.
- Identify host or guest, single system or fleet, one VM or all VMs.
- Record exact time and timezone, symptom, error or bugcheck, build versions, hardware/firmware, and recent changes.
- Classify: crash, hang, boot failure, performance, device, migration, or management-plane failure.
- Reboot, forced crash, migration, or large support-bundle capture needs approval.

## Instructions

### Build a timeline and layer map

Layers: workload, guest OS/kernel/drivers, virtual devices, hypervisor, host kernel/drivers, hardware/firmware. Correlate events across them.

Keep management-plane events separate from data-plane failures. Normalize clock skew before ordering events.

### Collect evidence

Read-only first; exact artifacts, not screenshots or paraphrases.

| Area | Minimum evidence |
|---|---|
| Kernel, any OS | Kernel logs, panic or crash dump, loaded drivers, firmware and kernel build |
| Xen | Hypervisor and dom0 logs, `xl dmesg`, `xl info`, toolstack logs, guest console |
| KVM | Host kernel logs, QEMU and libvirt logs, guest configuration, `kvm_stat` when available |
| VMware | VMkernel, hostd, vpxa or vpxd logs as applicable, the affected VM's runtime log (vmware.log on its datastore), VM configuration, crash dumps |
| Windows | System and Application event logs, bugcheck parameters, WER or memory dump, driver list, Hyper-V logs when applicable |
| Healthy peer | Matching versions and workload, configuration differences, baseline counters |

Check vendor advisories only for the exact versions present. Do not treat the first driver or module in a stack as proven cause.

### Form and falsify one hypothesis

- Write one mechanism: "Layer X causes Y because Z."
- Rank by evidence, timing, failure breadth, and recent changes.
- Compare with a healthy peer. Absence of logs is not evidence of health.
- Run the smallest read-only test that can disprove the mechanism.
- Failed test? Record it and replace the hypothesis. Never stack speculative changes.

### Change and verify

- Change one variable at the responsible layer. State rollback before acting.
- Reproduce and verify under the same conditions when safe; check stability, performance, and neighboring guests or services.

## Examples

- One guest stalls while its peers stay responsive: compare guest I/O waits and host storage latency over the same interval.
- All guests stall together: check shared host and storage events before changing a guest driver.

## Limitations

No root cause yet? State unknowns. Hand off the timeline, artifacts, tested hypotheses, ruled-out layers, and next safe experiment.

## Troubleshooting

Three failed fixes? Stop. Reassess the layer model or escalate with evidence.

- **Crash:** preserve the dump; capture bugcheck or panic, stack, and exact module builds.
- **Hang:** separate CPU spin from blocking; compare vCPU and pCPU, run queues, and I/O waits.
- **Performance:** baseline first; check CPU ready or steal, NUMA, memory pressure, ballooning or swap, I/O latency, packet drops, and host contention.
- **Intermittent:** capture continuously, bounded retention. One clean run proves nothing.
