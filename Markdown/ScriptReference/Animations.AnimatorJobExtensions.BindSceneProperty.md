---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimatorJobExtensions.BindSceneProperty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimatorJobExtensions.BindSceneProperty.html"
source_sha256: 4c6e5ae9fa9b4ccfcb0765118fb2195fecbadac637cd8a636db11f8c68da2c8b
---

# [AnimatorJobExtensions](Animations.AnimatorJobExtensions.md).BindSceneProperty

## Declaration

```csharp
public static Animations.PropertySceneHandle BindSceneProperty(Animator animator,
Transform transform,
Type type,
string property);
```

## Declaration

```csharp
public static Animations.PropertySceneHandle BindSceneProperty(Animator animator,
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
| isObjectReference | isObjectReference need to be set to true if the property to bind does access an Object like [SpriteRenderer.sprite](SpriteRenderer-sprite.md). |

### Returns

**PropertySceneHandle**
Returns the PropertySceneHandle that represents the new binding.

### Description

Create a PropertySceneHandle representing the new binding on the [Component](Component.md) property of a [Transform](Transform.md) in the Scene.

You can bind a property that doesn't exist yet. For example you can bind a property on a [MonoBehaviour](MonoBehaviour.md) that will be added later dynamically. In this case, you need to manually resolve the handle after adding the [MonoBehaviour](MonoBehaviour.md) on the [GameObject](GameObject.md), using [ResolveAllSceneHandles](Animations.AnimatorJobExtensions.ResolveAllSceneHandles.md).
