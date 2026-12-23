---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableCpuBoost.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.IDevicePerformanceLevelControl.EnableCpuBoost.html"
source_sha256: 367fc624abfc910ed43fc63a1a8b69035735a72331c61e927ad072aeba41edaa
---

# [IDevicePerformanceLevelControl](AdaptivePerformance.Provider.IDevicePerformanceLevelControl.md).EnableCpuBoost

## Declaration

```csharp
public bool EnableCpuBoost();
```

### Returns

**bool**
Returns true on success. When this fails, it means that the system took control and does not allow boosts.

### Description

Request a CPU performance boost.
