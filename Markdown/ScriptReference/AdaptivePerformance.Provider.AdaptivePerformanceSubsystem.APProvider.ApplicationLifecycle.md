---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.ApplicationLifecycle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.ApplicationLifecycle.html"
source_sha256: 517206b1b3046f4dc8047514398dfff555efb08c644b93a35acb1e18dd21f389
---

# [AdaptivePerformanceSubsystem.APProvider](AdaptivePerformance.Provider.AdaptivePerformanceSubsystem.APProvider.md).ApplicationLifecycle

## Declaration

```csharp
public AdaptivePerformance.Provider.IApplicationLifecycle ApplicationLifecycle;
```

### Description

Application lifecycle events to be consumed by subsystem.
Can be null if the subsystem does not need special handling on life-cycle events.
The returned reference does not change after startup.
