---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetAnimatableBindings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetAnimatableBindings.html"
source_sha256: 871c907afafd96c8664b94a3c41bbedd29b8d36a35b93c4c2acadc328bfd1018
---

# [AnimationUtility](AnimationUtility.md).GetAnimatableBindings

## Declaration

```csharp
public static EditorCurveBinding[] GetAnimatableBindings(GameObject targetObject,
GameObject root);
```

### Description

Retrieves the animatable bindings for a specific GameObject.

Use this method to find which can be animated for a GameObject.  
  
The root GameObject does not need to be an actual root, but it must be higher in the hierarchy than the target. The target and root may also be the same GameObject.
