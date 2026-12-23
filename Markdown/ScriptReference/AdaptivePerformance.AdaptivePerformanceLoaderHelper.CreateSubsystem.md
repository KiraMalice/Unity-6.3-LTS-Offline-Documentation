---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AdaptivePerformance.AdaptivePerformanceLoaderHelper.CreateSubsystem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AdaptivePerformance.AdaptivePerformanceLoaderHelper.CreateSubsystem.html"
source_sha256: 4558d19c851911ee955bd8e186dc6c9b3309718c30a46a907fd7af76a3826484
---

# [AdaptivePerformanceLoaderHelper](AdaptivePerformance.AdaptivePerformanceLoaderHelper.md).CreateSubsystem

## Declaration

```csharp
protected void CreateSubsystem(List<TDescriptor> descriptors,
string id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| descriptors | List of TDescriptor instances to use for subsystem matching. |
| id | The identifier key of the particualr subsystem implementation being requested. |

### Description

Creates a subsystem with a given list of descriptors and a specific subsystem id.
