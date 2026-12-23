---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.UnbindAllSceneHandles.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.UnbindAllSceneHandles.html"
source_sha256: c61182716cbe74f8ed94c28be7a234e28e5f8eb5def74dea629e436561679dde
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).UnbindAllSceneHandles

## Declaration

```csharp
public static void UnbindAllSceneHandles(Animator animator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |

### Description

Removes all PropertySceneHandles and TransformSceneHandles associated with the [Animator](Animator.md) instance. Use this method to manage the lifecycle of scene handles when the animated hierarchy changes.
