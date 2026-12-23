---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationClip-frameRate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationClip-frameRate.html"
source_sha256: 2526ae184c5025bfa932cd3d99ebcde9527a3919263edf9e77f09a58fadc109c
---

# [AnimationClip](AnimationClip.md).frameRate

[Switch to Manual](../Manual/class-AnimationClip.md "Go to AnimationClip Component in the Manual")

## Declaration

```csharp
public float frameRate;
```

### Description

Frame rate at which keyframes are sampled. (Read Only)

This is the frame rate that was used in the
animation program you used to create the animation or model.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour
{
    public Animation anim;

    void Update()
    {
        // Prints the frame rate of the animation clip to the console
        print(anim["walk"].clip.frameRate);
    }
}
```
