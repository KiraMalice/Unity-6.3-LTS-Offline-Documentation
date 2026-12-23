---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState-enabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState-enabled.html"
source_sha256: de14365367b911a18677a4ba4b8ddfcd4c4aced87f8074f647971f304b159960
---

# [AnimationState](AnimationState.md).enabled

## Declaration

```csharp
public bool enabled;
```

### Description

Enables / disables the animation.

For the animation to take any effect the weight also needs to be set to a value higher than zero.
If the animation is disabled, time will be paused until the animation is enabled again.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        // Enable the walk cycle
        anim["Walk"].enabled = true;
        anim["Walk"].weight = 1.0f;
    }
}
```
