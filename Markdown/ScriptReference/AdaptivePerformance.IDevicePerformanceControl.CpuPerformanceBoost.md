---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IDevicePerformanceControl.CpuPerformanceBoost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IDevicePerformanceControl.CpuPerformanceBoost.html"
source_sha256: 7d853a5ce2bb2fb6437df7e5b07577d81a685eb8a07780bb732c0b321d738a74
---

# [IDevicePerformanceControl](AdaptivePerformance.IDevicePerformanceControl.md).CpuPerformanceBoost

## Declaration

```csharp
public bool CpuPerformanceBoost;
```

### Description

The requested CPU boost mode state.
Enabled typically allows CPU cores to run at higher clock speeds.
The consequence is that thermal warnings and throttling might happen sooner when the device cannot sustain high clock speeds.
Changes are applied once per frame.
It is recommended to not use a boost often and certainly not continuously to save power.
