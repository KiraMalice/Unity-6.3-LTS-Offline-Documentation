---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxCpuPerformanceLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxCpuPerformanceLevel.html"
source_sha256: b788e3f0043653a698b1a0ef6277e71b46898185406d688fe07881213db021e0
---

# [IDevicePerformanceLevelControl](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.md).MaxCpuPerformanceLevel

## Declaration

```csharp
public int MaxCpuPerformanceLevel;
```

### Description

Maximum supported CPU performance level. This should not change after startup.
[Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md) in case performance levels are not supported.
Value in the range of [Constants.MinCpuPerformanceLevel](AdaptivePerformance.Constants.MinCpuPerformanceLevel.md), 10].
