---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.ApplicationLifecycle.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.ApplicationLifecycle.html"
source_sha256: ecded52127c09af7e599ef98d948c99a3f6b97f2d64ef8d0abd7f9e2e15f4c8b
---

# [AdaptivePerformanceSubsystemBase<T0,T1,T2>](AdaptivePerformance.Provider.AdaptivePerformanceSubsystemBase_3.md).ApplicationLifecycle

## Declaration

```csharp
public AdaptivePerformance.Provider.IApplicationLifecycle ApplicationLifecycle;
```

### Description

Application lifecycle events to be consumed by subsystem.
Can be null if the subsystem does not need special handling on life-cycle events.
The returned reference does not change after startup.
