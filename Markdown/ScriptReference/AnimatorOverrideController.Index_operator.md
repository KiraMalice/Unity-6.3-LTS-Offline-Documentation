---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimatorOverrideController.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimatorOverrideController.Index_operator.html"
source_sha256: 5be1081da1008586af0dd7315f866f122ca3d4e0c6200e125fde6443eb63010e
---

# [AnimatorOverrideController](AnimatorOverrideController.md).this[string]

## Declaration

```csharp
public AnimationClip this[string];
```

## Declaration

```csharp
public AnimationClip this[AnimationClip];
```

### Description

Returns either the overriding Animation Clip if set or the original Animation Clip named name.

Note: You should avoid calling this function more than once per frame per Animator as each call will trigger a reallocation of the animator's clip bindings. Instead use [AnimatorOverrideController.ApplyOverrides](AnimatorOverrideController.ApplyOverrides.md).
