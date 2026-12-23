---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceIndexer.ThermalAction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceIndexer.ThermalAction.html"
source_sha256: 9df01c1b783f6a0a11a651e7d4ca20a51718b0f458d83ceae93eff71dd3a1865
---

# [AdaptivePerformanceIndexer](AdaptivePerformance.AdaptivePerformanceIndexer.md).ThermalAction

## Declaration

```csharp
public AdaptivePerformance.StateAction ThermalAction;
```

### Description

Current determined action needed from thermal state.
Action [StateAction.Increase](AdaptivePerformance.StateAction.Increase.md) will be ignored if PerformanceAction is decreasing.
