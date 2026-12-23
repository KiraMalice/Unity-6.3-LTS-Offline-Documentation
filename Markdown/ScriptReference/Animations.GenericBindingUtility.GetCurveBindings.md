---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.GenericBindingUtility.GetCurveBindings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.GenericBindingUtility.GetCurveBindings.html"
source_sha256: a1c3ab0f335df746ceb85fcb2fc3313643610b27d8ff1e937f3260de4fb95310
---

# [GenericBindingUtility](Animations.GenericBindingUtility.md).GetCurveBindings

## Declaration

```csharp
public static GenericBinding[] GetCurveBindings(AnimationClip clip);
```

### Parameters

| Parameter | Description |
| --- | --- |
| clip | The animation clip. |

### Returns

**GenericBinding[]**
Returns an array of [GenericBinding](Animations.GenericBinding.md) for the animation curves. Returns an empty array if the animation clip has no animation curves.

### Description

Retrieves the curve bindings from an animation clip.
