---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticRunning.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticRunning.html"
source_sha256: 9f4532f1a96a7d5d0d7267bf62113a1ec3180e8a55565b20698fcad5dc99174a
---

# [AdaptivePerformanceManagerSettings](AdaptivePerformance.AdaptivePerformanceManagerSettings.md).automaticRunning

## Declaration

```csharp
public bool automaticRunning;
```

### Description

Get and set the automatic running state for this manager. When this is true, the manager will call StartSubsystems
and StopSubsystems APIs at appropriate times. When false, or when automaticLoading is false,
it is up to the user of the manager to handle that same functionality.
