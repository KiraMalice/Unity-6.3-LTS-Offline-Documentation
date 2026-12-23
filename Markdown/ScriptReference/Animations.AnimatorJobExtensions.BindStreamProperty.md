---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.BindStreamProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.BindStreamProperty.html"
source_sha256: 71f300dd12ea8b9f740ccede41dfc77aa97500dd2c9bf6ebd0f8637d9ff3cc3b
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).BindStreamProperty

## Declaration

```csharp
public static Animations.PropertyStreamHandle BindStreamProperty(Animator animator,
Transform transform,
Type type,
string property);
```

## Declaration

```csharp
public static Animations.PropertyStreamHandle BindStreamProperty(Animator animator,
Transform transform,
Type type,
string property,
bool isObjectReference = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| animator | The [Animator](Animator.md) instance that calls this method. |
| transform | The [Transform](Transform.md) to target. |
| type | The [Component](Component.md) type. |
| property | The property to bind. |
| isObjectReference | isObjectReference need to be set to true if the property to bind does animate an Object like [SpriteRenderer.sprite](SpriteRenderer-sprite.md). |

### Returns

**PropertyStreamHandle**
Returns the PropertyStreamHandle that represents the new binding.

### Description

Create a PropertyStreamHandle representing the new binding on the [Component](Component.md) property of a [Transform](Transform.md) already bound to the [Animator](Animator.md).

You can bind a property that doesn't exist yet. For example you can bind a property on a [MonoBehaviour](MonoBehaviour.md) that will be added later dynamically. In this case, you need to manually resolve the handle after adding the [MonoBehaviour](MonoBehaviour.md) on the [GameObject](GameObject.md), using [ResolveAllStreamHandles](Animations.AnimatorJobExtensions.ResolveAllStreamHandles.md).
