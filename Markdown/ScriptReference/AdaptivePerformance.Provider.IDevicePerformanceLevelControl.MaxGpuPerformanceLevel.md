---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxGpuPerformanceLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.MaxGpuPerformanceLevel.html"
source_sha256: 1c15523c031f79fa8e83c7c7ad5f467f8b46e9bd2aded7ba209863bb80417157
---

# [IDevicePerformanceLevelControl](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.md).MaxGpuPerformanceLevel

## Declaration

```csharp
public int MaxGpuPerformanceLevel;
```

### Description

Maximum supported GPU performance level. This should not change after startup.
[Constants.UnknownPerformanceLevel](AdaptivePerformance.Constants.UnknownPerformanceLevel.md) in case performance levels are not supported.
Value in the range of [Constants.MinGpuPerformanceLevel](AdaptivePerformance.Constants.MinGpuPerformanceLevel.md), 10].
