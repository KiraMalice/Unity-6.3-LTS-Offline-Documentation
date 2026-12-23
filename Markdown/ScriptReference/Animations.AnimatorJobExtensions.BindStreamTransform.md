---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.BindStreamTransform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.BindStreamTransform.html"
source_sha256: 7c134db7483da848c7fa26cff015b08497ef35dc5f9759390ec314c96fda93f1
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).BindStreamTransform

## Declaration

```csharp
public static Animations.TransformStreamHandle BindStreamTransform(Animator animator,
Transform transform);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |
| transform | The [Transform](Transform.md) to bind. |

### Returns

**TransformStreamHandle**
Returns the TransformStreamHandle that represents the new binding.

### Description

Create a TransformStreamHandle representing the new binding between the [Animator](Animator.md) and a [Transform](Transform.md) already bound to the [Animator](Animator.md).
