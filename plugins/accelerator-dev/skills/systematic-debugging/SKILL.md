---
name: systematic-debugging
description: Find root cause before changes. Invoke before proposing any fix when something is crashing, panicking, hanging, slow, failing to boot, or regressed and the cause is unknown - kernel panics, Xen, KVM, VMware, Windows host or guest crashes, boot failures after an update, latency or performance regressions after a deploy, or unexpected behavior.
---

# systematic system debugging

Evidence first. No production change without a supported mechanism and rollback.

## 1. Protect and scope

- Ask impact, privilege, and change window. Preserve logs and dumps before cleanup.
- Identify host or guest, single system or fleet, one VM or all VMs.
- Record exact time and timezone, symptom, error or bugcheck, build versions, hardware/firmware, and recent changes.
- Classify: crash, hang, boot failure, performance, device, migration, or management-plane failure.
- Reboot, forced crash, migration, or large support-bundle capture needs approval.

## 2. Build timeline and layer map

Correlate events across:
workload -> guest OS -> guest kernel/drivers -> virtual devices -> hypervisor -> host kernel/drivers -> hardware/firmware.

Keep management-plane events separate from data-plane failures. Normalize clock skew before ordering events.

## 3. Collect evidence

Start read-only. Prefer exact artifacts over screenshots or paraphrases.

| Area | Minimum evidence |
|---|---|
| Kernel, any OS | Kernel logs, panic or crash dump, loaded drivers, firmware and kernel build |
| Xen | Hypervisor and dom0 logs, `xl dmesg`, `xl info`, toolstack logs, guest console |
| KVM | Host kernel logs, QEMU and libvirt logs, guest configuration, `kvm_stat` when available |
| VMware | VMkernel, hostd, vpxa or vpxd logs as applicable, `vmware.log`, VM configuration, crash dumps |
| Windows | System and Application event logs, bugcheck parameters, WER or memory dump, driver list, Hyper-V logs when applicable |
| Healthy peer | Matching versions and workload, configuration differences, baseline counters |

Check vendor advisories only for the exact versions present. Do not treat the first driver or module in a stack as proven cause.

## 4. Form and falsify one hypothesis

- Write one mechanism: "Layer X causes Y because Z."
- Rank by evidence, timing, failure breadth, and recent changes.
- Compare with a healthy peer. Absence of logs is not evidence of health.
- Run the smallest read-only test that can disprove the mechanism.
- Failed test? Record it and replace the hypothesis. Never stack speculative changes.

## 5. Change and verify

- Change one variable at the responsible layer. State rollback before acting.
- Reproduce and verify under the same conditions when safe.
- Check stability, performance, and neighboring guests or services.
- Three failed fixes? Stop. Reassess the layer model or escalate with evidence.

No root cause yet? State unknowns. Hand off the timeline, artifacts, tested hypotheses, ruled-out layers, and next safe experiment.

## Triage shortcuts

- **Crash:** preserve the dump; capture bugcheck or panic, stack, and exact module builds.
- **Hang:** separate CPU spin from blocking; compare vCPU and pCPU, run queues, and I/O waits.
- **Performance:** baseline first; check CPU ready or steal, NUMA, memory pressure, ballooning or swap, I/O latency, packet drops, and host contention.
- **Intermittent:** capture continuously with bounded retention. One clean run proves nothing.
