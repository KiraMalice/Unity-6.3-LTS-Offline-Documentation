---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IAdaptivePerformance.DeinitializeAdaptivePerformance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IAdaptivePerformance.DeinitializeAdaptivePerformance.html"
source_sha256: e624203e51e906f6ac2be9ea1cd7661a3785177c33897caa5d4ece99ff4b1db9
---

# [IAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.md).DeinitializeAdaptivePerformance

## Declaration

```csharp
public void DeinitializeAdaptivePerformance();
```

### Description

Stops Adaptive Performance (if still running) and initiates the tear down process. When this completes
successfully, Initialized will be `false`.
