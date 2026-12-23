---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IAnimationClipSource.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IAnimationClipSource.html"
source_sha256: 21ed314b1278bd3985967423bb4b084b42a02fb8dc1f04d03b9cde847ec1c03f
---

# IAnimationClipSource

interface in
UnityEngine

## Declaration

```csharp

```

### Description

Use this interface to have a class provide its own list of Animation Clips to the Animation Window. The class must inherit from [MonoBehaviour](MonoBehaviour.md).

This interface requires an [Animator](Animator.md) or [Animation](Animation.md) component to preview Animation Clips in the Scene. Additional resources: [AnimationUtility.GetAnimationClips](AnimationUtility.GetAnimationClips.md).

### Public Methods

| Method | Description |
| --- | --- |
| [GetAnimationClips](IAnimationClipSource.GetAnimationClips.md) | Returns a list of Animation Clips. |
