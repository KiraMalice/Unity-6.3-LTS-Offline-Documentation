---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertyStreamHandle.Resolve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertyStreamHandle.Resolve.html"
source_sha256: e29c48abfbbc9226731e00e575e9d60bb2c748d4dffe907965b696049ee249a2
---

# [PropertyStreamHandle](Animations.PropertyStreamHandle.md).Resolve

## Declaration

```csharp
public void Resolve(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) that holds the animated values. |

### Description

Resolves the handle.

Handles are lazily resolved as they're accessed, but in order to prevent unwanted CPU spikes, this method allows to resolve handles in a deterministic way.
Additional resources: [IsResolved](Animations.PropertyStreamHandle.IsResolved.md), [AnimatorJobExtensions.ResolveAllStreamHandles](Animations.AnimatorJobExtensions.ResolveAllStreamHandles.md).
