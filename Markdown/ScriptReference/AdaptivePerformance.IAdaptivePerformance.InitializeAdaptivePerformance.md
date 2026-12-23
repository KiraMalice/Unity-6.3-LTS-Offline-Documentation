---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IAdaptivePerformance.InitializeAdaptivePerformance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IAdaptivePerformance.InitializeAdaptivePerformance.html"
source_sha256: a0b92a2ab05ca9fadf0648ff1318ab0f887da5d460821205670d4e15d88b5163
---

# [IAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.md).InitializeAdaptivePerformance

## Declaration

```csharp
public void InitializeAdaptivePerformance();
```

### Description

Initiates the initialization process for Adaptive Performance by attempting to initialize the loaders. When
this completes successfully, Initialized will be `true`. Adaptive Performance can now be
started by calling the StartAdaptivePerformance method.
