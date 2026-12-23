---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animation.Index_operator.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animation.Index_operator.html"
source_sha256: 466b01fa1b30bacd930e58d0f6647d69de899f2d5b7f6968e3188f99541592ac
---

# [Animation](Animation.md).this[string]

[Switch to Manual](../Manual/class-Animation.md "Go to Animation Component in the Manual")

## Declaration

```csharp
public AnimationState this[string];
```

### Description

Returns the animation state named `name`.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        // Get the walk animation state  and set its speed
        anim["walk"].speed = 2.0f;

        // Get the run animation state and set its weight
        anim["run"].weight = 0.5f;
    }
}
```
