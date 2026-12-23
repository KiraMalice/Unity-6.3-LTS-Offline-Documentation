---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GenericBindingUtility.GetAnimatableBindings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GenericBindingUtility.GetAnimatableBindings.html"
source_sha256: 754776aaa65db272a17b56e4eba4d5b09077a23c62417e830efb548cf0b6b70e
---

# [GenericBindingUtility](Animations.GenericBindingUtility.md).GetAnimatableBindings

## Declaration

```csharp
public static GenericBinding[] GetAnimatableBindings(GameObject targetObject,
GameObject root);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetObject | The target [GameObject](GameObject.md) to extract the bindings from. |
| root | A [GameObject](GameObject.md) ancestor of targetObject. Use the ancestor to locate the targetObject within a transform hierarchy. |

### Returns

**GenericBinding[]**
Returns an array of [GenericBinding](Animations.GenericBinding.md). Returns an empty array if the targetObject has no animatable properties.

### Description

Retrieves the animatable bindings for a specific GameObject.
