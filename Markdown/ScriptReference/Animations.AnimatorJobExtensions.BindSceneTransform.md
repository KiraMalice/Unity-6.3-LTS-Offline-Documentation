---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.BindSceneTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.BindSceneTransform.html"
source_sha256: 921bb72023d38ba4d0cdc32b6ce78964e48dfc2ec3bc9aceef22ffacdca02cac
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).BindSceneTransform

## Declaration

```csharp
public static Animations.TransformSceneHandle BindSceneTransform(Animator animator,
Transform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |
| transform | The [Transform](Transform.md) to bind. |

### Returns

**TransformSceneHandle**
Returns the TransformSceneHandle that represents the new binding.

### Description

Create a TransformSceneHandle representing the new binding between the [Animator](Animator.md) and a [Transform](Transform.md) in the Scene.
