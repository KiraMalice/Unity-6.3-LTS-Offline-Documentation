---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticLoading.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceManagerSettings-automaticLoading.html"
source_sha256: d37dab2eb7acaccdbbb2e8a72bce418336d2cc9089e715d5efb3c50840f5d2bf
---

# [AdaptivePerformanceManagerSettings](AdaptivePerformance.AdaptivePerformanceManagerSettings.md).automaticLoading

## Declaration

```csharp
public bool automaticLoading;
```

### Description

Get and set Automatic Loading state for this manager. When this is true, the manager will automatically call
InitializeLoader and DeinitializeLoader for you. When false, automaticRunning
is also set to false and remains that way. This means that disabling automatic loading disables all automatic behavior
for the manager.
