---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.IsResolved.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.IsResolved.html"
source_sha256: a4a55c8fa268f8ed75c855c41cf77ad48b4be7e9cabcc89595ea851d8ad88056
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).IsResolved

## Declaration

```csharp
public bool IsResolved(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |

### Returns

**bool**
Returns `true` if the handle is resolved, `false` otherwise.

### Description

Returns whether or not the handle is resolved.

A PropertyStreamHandle is resolved if it is valid, if it has the same bindings version than the one in the stream, and if it is bound to the property in the stream. A PropertyStreamHandle can become unresolved if the animator bindings have changed or if the property doesn't exist anymore (e.g. the component has been removed).  
  
Additional resources: [Resolve](Animations.PropertyStreamHandle.Resolve.md), and [IsValid](Animations.PropertyStreamHandle.IsValid.md).
