---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationUtility.GetAnimationClips.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationUtility.GetAnimationClips.html"
source_sha256: fda1292a2572054565fd53ad2bc510bdf1f0f38dce6ba0c27af6b7995581aef2
---

# [AnimationUtility](AnimationUtility.md).GetAnimationClips

## Declaration

```csharp
Obsolete 


public static AnimationClip[] GetAnimationClips(Animation component);
```

## Declaration

```csharp
public static AnimationClip[] GetAnimationClips(GameObject gameObject);
```

### Description

Retrieves an array of animation clips associated with a GameObject or component. `GetAnimationClips(Animation)` is obsolete and has been replaced with `GetAnimationClips(GameObject)`.

This method retrieves animation clips from the [Animator](Animator.md) or [Animation](Animation.md) component. This method works with any component that has implemented the [IAnimationClipSource](IAnimationClipSource.md) interface.
