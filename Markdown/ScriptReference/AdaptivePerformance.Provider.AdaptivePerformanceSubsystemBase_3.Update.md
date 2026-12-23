---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.Update.html"
source_sha256: 7a1dd8f0733ce719e490610134d9cead05511b2f6af7bffba9930f77cbe5cad1
---

# [AdaptivePerformanceSubsystemBase<T0,T1,T2>](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.md).Update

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
