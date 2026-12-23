---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CullingGroup.StateChanged.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CullingGroup.StateChanged.html"
source_sha256: 0a6141abb37d872adbb2182473b811797489c9cf7ceea9be180be3077fe7aa86
---

# [CullingGroup](CullingGroup.md).StateChanged

## Declaration

```csharp
public delegate void StateChanged(CullingGroupEvent sphere);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sphere | A [CullingGroupEvent](CullingGroupEvent.md) that provides information about the sphere that has changed. |

### Description

This delegate is used for recieving a callback when a sphere's distance or visibility state has changed.

SA: CullingGroup.onStateChanged.
