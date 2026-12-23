---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IDevicePerformanceControl.GpuPerformanceBoost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IDevicePerformanceControl.GpuPerformanceBoost.html"
source_sha256: 9209d77d2f2fa075146f775e8fad9d0136836dfef7c6fff70649a14cd831d52c
---

# [IDevicePerformanceControl](AdaptivePerformance.IDevicePerformanceControl.md).GpuPerformanceBoost

## Declaration

```csharp
public bool GpuPerformanceBoost;
```

### Description

The requested GPU boost mode state.
Enabled typically allows GPU cores to run at higher clock speeds.
The consequence is that thermal warnings and throttling might happen sooner when the device cannot sustain high clock speeds.
Changes are applied once per frame.
It is recommended to not use a boost often and certainly not continuously to save power.
