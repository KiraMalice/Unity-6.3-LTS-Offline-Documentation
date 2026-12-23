---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.TransformStreamHandle.Resolve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.TransformStreamHandle.Resolve.html"
source_sha256: a611247b2fba13785039b8a80b84a64fdc661a3fd94f9348822e277ceeffd1e6
---

# [TransformStreamHandle](Animations.TransformStreamHandle.md).Resolve

## Declaration

```csharp
public void Resolve(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |

### Description

Bind this handle with an animated values from the [AnimationStream](Animations.AnimationStream.md).

Handles are lazily resolved as they're accessed, but in order to prevent unwanted CPU spikes, this method allows to resolve handles in a deterministic way.
Additional resources: [IsResolved](Animations.TransformStreamHandle.IsResolved.md), [AnimatorJobExtensions.ResolveAllStreamHandles](Animations.AnimatorJobExtensions.ResolveAllStreamHandles.md).
