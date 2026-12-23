---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IDevicePerformanceControl.GpuLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IDevicePerformanceControl.GpuLevel.html"
source_sha256: 201902b96ef09c87030b01002e9e2fb4be54867b7a4b49741cf9f05de776582e
---

# [IDevicePerformanceControl](AdaptivePerformance.IDevicePerformanceControl.md).GpuLevel

## Declaration

```csharp
public int GpuLevel;
```

### Description

The requested GPU performance level.
Higher levels typically allow the GPU to run at higher clock speeds.
The consequence is that thermal warnings and throttling might happen sooner when the device cannot sustain high clock speeds.
Changes are applied once per frame.
It is recommended to set the GpuLevel as low as possible to save power.
The valid value range is [Constants.MinGpuPerformanceLevel](AdaptivePerformance.Constants.MinGpuPerformanceLevel.md), [IDevicePerformanceControl.MaxGpuPerformanceLevel](AdaptivePerformance.IDevicePerformanceControl.MaxGpuPerformanceLevel.md)].
