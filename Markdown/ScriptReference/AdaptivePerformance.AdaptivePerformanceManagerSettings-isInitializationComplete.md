---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings-isInitializationComplete.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings-isInitializationComplete.html"
source_sha256: 7a5d7626a06d02c77785457e75c0773192c6cca50c0cf0dd4c16fabb8f60d965
---

# [AdaptivePerformanceManagerSettings](AdaptivePerformance.AdaptivePerformanceManagerSettings.md).isInitializationComplete

## Declaration

```csharp
public bool isInitializationComplete;
```

### Description

Read-only boolean that is true if initialization is completed and false otherwise. Because initialization is
handled as a Coroutine, applications that use the auto-lifecycle management of AdaptivePerformanceManager
will need to wait for init to complete before checking for an ActiveLoader and calling StartSubsystems.
