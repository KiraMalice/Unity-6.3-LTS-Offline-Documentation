---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState-time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState-time.html"
source_sha256: c81f21a649d1b19908cfa022f30b882f502ba22fdc37e745cf3e0488e1ed55ef
---

# [AnimationState](AnimationState.md).time

## Declaration

```csharp
public float time;
```

### Description

The current time of the animation.

If the time is larger than length it will be wrapped according to wrapMode.
The value can be larger than the animations length.
In this case playback mode will remap the time before sampling.
This value usually goes from 0 to infinity.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        // Rewind the walk animation
        anim["Walk"].time = 0.0f;
    }
}
```
