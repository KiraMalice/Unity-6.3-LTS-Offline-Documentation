---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationClip-legacy.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationClip-legacy.html"
source_sha256: 6ba7e86b7fc805e252f5797054b49ba589df8b950d70a7f53830914db3a3c72d
---

# [AnimationClip](AnimationClip.md).legacy

[Switch to Manual](../Manual/class-AnimationClip.md "Go to AnimationClip Component in the Manual")

## Declaration

```csharp
public bool legacy;
```

### Description

Set to true if the AnimationClip will be used with the Legacy Animation component ( instead of the Animator ).

```csharp
// Create a new MonoBehaviour in your project and paste in the following code.

using UnityEngine;

// The example creates a new MonoBehaviour that is used alongside a Camera component.
// At runtime, the component will create a procedural clip to animate the Camera field of view
// property and automatically play that clip on an Animation component.
[RequireComponent(typeof(Camera))]
public class ProceduralFieldOfViewAnimation : MonoBehaviour
{
    void OnEnable()
    {
        AnimationClip clip = new AnimationClip();
        AnimationCurve curve = AnimationCurve.Linear(0.0f, 60.0f, 10.0f, 90.0f);
        clip.SetCurve("", typeof(Camera), "field of view", curve);
        clip.legacy = true;

        if (!TryGetComponent<Animation>(out var animation))
            animation = gameObject.AddComponent<Animation>();

        animation.AddClip(clip, "animfov");
        animation.Play("animfov");
    }
}
```
