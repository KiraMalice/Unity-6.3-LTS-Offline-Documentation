---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.LifecycleEventHandler.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.LifecycleEventHandler.html"
source_sha256: 2f161ed79d1ec667a4b6d981b20769d37e92244009ed3c60e02736e5699ab353
---

# LifecycleEventHandler

## Declaration

```csharp
public delegate void LifecycleEventHandler(AdaptivePerformance.IAdaptivePerformance instance,
AdaptivePerformance.LifecycleChangeType changeType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instance | [IAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.md) instance. |
| changeType | Type of lifecycle change on `instance` |

### Description

Adaptive Performance lifecycle events which are sent when the lifecycle of [IAdaptivePerformance](AdaptivePerformance.IAdaptivePerformance.md)
is changed.
