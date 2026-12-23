---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformStreamHandle.IsResolved.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformStreamHandle.IsResolved.html"
source_sha256: 7c1a39ff3f6b5af44aeae48202ee1f79ef2a79874d79455e6bc2f733c5d4612c
---

# [TransformStreamHandle](Animations.TransformStreamHandle.md).IsResolved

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

Returns whether this handle is resolved.

A TransformStreamHandle is resolved if it is valid, if it has the same bindings version than the one in the stream, and if it is bound to the transform in the stream. A TransformStreamHandle can become unresolved if the animator bindings have changed or if the transform had been destroyed.  
  
Additional resources: [Resolve](Animations.TransformStreamHandle.Resolve.md), and [IsValid](Animations.TransformStreamHandle.IsValid.md).
