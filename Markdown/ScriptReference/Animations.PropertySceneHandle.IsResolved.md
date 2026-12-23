---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.IsResolved.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.IsResolved.html"
source_sha256: a892928fae856f0f28d60924a1fc62362233fe0b3a2a6f15cb97c6f67ea536ba
---

# [PropertySceneHandle](Animations.PropertySceneHandle.md).IsResolved

## Declaration

```csharp
public bool IsResolved(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) managing this handle. |

### Returns

**bool**
Returns `true` if the handle is resolved, `false` otherwise.

### Description

Returns whether or not the handle is resolved.

A PropertySceneHandle is resolved if it is valid, and if it is bound to the property. A PropertySceneHandle can become unresolved if the property doesn't exist anymore (e.g. the component has been removed).  
  
Additional resources: [Resolve](Animations.PropertySceneHandle.Resolve.md), and [IsValid](Animations.PropertySceneHandle.IsValid.md).
