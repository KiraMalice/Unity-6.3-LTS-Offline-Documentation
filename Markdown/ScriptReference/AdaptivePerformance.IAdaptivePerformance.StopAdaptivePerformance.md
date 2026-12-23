---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.IAdaptivePerformance.StopAdaptivePerformance.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.IAdaptivePerformance.StopAdaptivePerformance.html"
source_sha256: dd1bb5478745a744bbf66de653af31be236a9f9883344e984c51ec507a184fd4
---

# [IAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.md).StopAdaptivePerformance

## Declaration

```csharp
public void StopAdaptivePerformance();
```

### Description

Attempts to stop Adaptive Performance by requesting the active loader and all subsystems to stop. When
this completes successfully, Active will be `false`.
