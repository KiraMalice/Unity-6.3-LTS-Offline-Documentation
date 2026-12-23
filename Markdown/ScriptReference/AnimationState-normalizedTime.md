---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState-normalizedTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState-normalizedTime.html"
source_sha256: 7a0b7b5db4bce879e7f3523cf15f9fa968a90b273d6c18838ae363785880948b
---

# [AnimationState](AnimationState.md).normalizedTime

## Declaration

```csharp
public float normalizedTime;
```

### Description

Normalized time of the State.

The normalized time is a progression ratio. The integer part is the number of times the State has looped.
The fractional part is a percentage (0-1) that represents the progress of the current loop.
For example, a normalized time of 0.5 means that the State has not looped (0) and is halfway (50% or .5) through the first loop.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        // Fast forward to the middle of the animation
        anim["Walk"].normalizedTime = 0.5f;
    }
}
```
