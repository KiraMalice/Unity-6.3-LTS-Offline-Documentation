---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.UnbindAllStreamHandles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.UnbindAllStreamHandles.html"
source_sha256: b8173270a15c0458f5ad154c7fc6a4a3fe40a0c9105381ac25dab42efaa27621
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).UnbindAllStreamHandles

## Declaration

```csharp
public static void UnbindAllStreamHandles(Animator animator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |

### Description

Removes all PropertyStreamHandles and TransformStreamHandles associated with the [Animator](Animator.md) instance. Use this method to manage the lifecycle of stream handles when the animated hierarchy changes.
