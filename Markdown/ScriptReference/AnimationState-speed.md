---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState-speed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState-speed.html"
source_sha256: 81a1c67c72cebe3fd184382d51297149214193693baaa64992b8e79c71886cf5
---

# [AnimationState](AnimationState.md).speed

## Declaration

```csharp
public float speed;
```

### Description

The playback speed of the animation. 1 is normal playback speed.

A negative playback speed will play the animation backwards.  
  
Additional resources: [AnimationState.time](AnimationState-time.md), [AnimationState.wrapMode](AnimationState-wrapMode.md) properties and [WrapMode](WrapMode.md) enum.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        // Walk at normal speed
        anim["Walk"].speed = 1.0f;

        // Walk at double speed
        anim["Walk"].speed = 2.0f;
    }
}
```
