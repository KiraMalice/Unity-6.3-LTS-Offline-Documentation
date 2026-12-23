---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IDevicePerformanceControl.CpuLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IDevicePerformanceControl.CpuLevel.html"
source_sha256: 014f7884e720f91ee07c98e9cdb5cff1df8c003aab983a7eaac3c25be8536a31
---

# [IDevicePerformanceControl](AdaptivePerformance.IDevicePerformanceControl.md).CpuLevel

## Declaration

```csharp
public int CpuLevel;
```

### Description

The requested CPU performance level.
Higher levels typically allow CPU cores to run at higher clock speeds.
The consequence is that thermal warnings and throttling might happen sooner when the device cannot sustain high clock speeds.
Changes are applied once per frame.
It is recommended to set the CpuLevel as low as possible to save power.
The valid value range is [Constants.MinCpuPerformanceLevel](AdaptivePerformance.Constants.MinCpuPerformanceLevel.md), [IDevicePerformanceControl.MaxCpuPerformanceLevel](AdaptivePerformance.IDevicePerformanceControl.MaxCpuPerformanceLevel.md)].
