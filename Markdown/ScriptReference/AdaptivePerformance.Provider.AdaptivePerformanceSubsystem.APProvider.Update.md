---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.Update.html"
source_sha256: 4c0ea82540a382a4dc5fc2cfd2d49a7be2c8cfcf510e004b730875bda8e733a9
---

# [AdaptivePerformanceSubsystem.APProvider](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.md).Update

## Declaration

```csharp
public AdaptivePerformance.Provider.PerformanceDataRecord Update();
```

### Returns

**PerformanceDataRecord**
Data structure with the most recent performance data.

### Description

To be called once per frame.
The returned data structure's fields are populated with the latest available data, according to the supported [Capabilities](Experimental.GraphView.Capabilities.md).
