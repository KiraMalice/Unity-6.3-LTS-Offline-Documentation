---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.PropertySceneHandle.Resolve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.PropertySceneHandle.Resolve.html"
source_sha256: d92a72c2b5ea08e32c89057693e6e4ece81a6b7386a6d93249e6761a6b789661
---

# [PropertySceneHandle](Animations.PropertySceneHandle.md).Resolve

## Declaration

```csharp
public void Resolve(Animations.AnimationStream stream);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The [AnimationStream](Animations.AnimationStream.md) managing this handle. |

### Description

Resolves the handle.

Handles are lazily resolved as they're accessed, but in order to prevent unwanted CPU spikes, this method allows to resolve handles in a deterministic way.
Additional resources: [IsResolved](Animations.PropertySceneHandle.IsResolved.md), [AnimatorJobExtensions.ResolveAllStreamHandles](Animations.AnimatorJobExtensions.ResolveAllStreamHandles.md).
