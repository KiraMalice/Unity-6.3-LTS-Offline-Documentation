---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.Update.html"
source_sha256: 349133cc6fa7e5345e4aae3f01dd413c08eebcc4e5a58265dac7083c83b0b0ed
---

# [AdaptivePerformanceSubsystem](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.md).Update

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
