---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.PerformanceMetrics.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.PerformanceMetrics.html"
source_sha256: e954eaea03f9648c53e67524ce243b557a3eeafb53d441bf5bb80cb5ca554762
---

# PerformanceMetrics

struct in
UnityEngine.AdaptivePerformance

/

Implemented in:[UnityEngine.AdaptivePerformanceModule](UnityEngine.AdaptivePerformanceModule.md)

## Declaration

```csharp

```

### Description

PerformanceMetrics store the current bottleneck, CPU, and GPU levels

### Properties

| Property | Description |
| --- | --- |
| [ClusterInfo](AdaptivePerformance.PerformanceMetrics.ClusterInfo.md) | Current CPU cluster information information. Updated at application startup. |
| [CpuPerformanceBoost](AdaptivePerformance.PerformanceMetrics.CpuPerformanceBoost.md) | CPU boosted. |
| [CurrentCpuLevel](AdaptivePerformance.PerformanceMetrics.CurrentCpuLevel.md) | Current CPU performance level. This value updates once per frame when changes are applied to IDevicePerformanceControl.CpuLevel. Value in the range Constants.MinCpuPerformanceLevel, IDevicePerformanceControl.MaxCpuPerformanceLevel] or Constants.UnknownPerformanceLevel. |
| [CurrentGpuLevel](AdaptivePerformance.PerformanceMetrics.CurrentGpuLevel.md) | Current GPU performance level. This value updates once per frame when changes are applied to IDevicePerformanceControl.GpuLevel. Value in the range Constants.MinGpuPerformanceLevel, IDevicePerformanceControl.MaxGpuPerformanceLevel] or Constants.UnknownPerformanceLevel. |
| [GpuPerformanceBoost](AdaptivePerformance.PerformanceMetrics.GpuPerformanceBoost.md) | GPU boosted. |
| [PerformanceBottleneck](AdaptivePerformance.PerformanceMetrics.PerformanceBottleneck.md) | Current performance bottleneck which describes if the program is CPU, GPU, or Application.targetFrameRate bound. |
