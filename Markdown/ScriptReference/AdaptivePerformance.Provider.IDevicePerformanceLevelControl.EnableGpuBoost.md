---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableGpuBoost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableGpuBoost.html"
source_sha256: 18c714fdd8abc7512b694447cc6d52d588ec652968a5e95bea33dc788c1fae7d
---

# [IDevicePerformanceLevelControl](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.md).EnableGpuBoost

## Declaration

```csharp
public bool EnableGpuBoost();
```

### Returns

**bool**
Returns true on success. When this fails, it means that the system took control and does not allow boosts.

### Description

Request a GPU performance boost.
