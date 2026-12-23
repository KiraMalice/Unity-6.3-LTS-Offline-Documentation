---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState-wrapMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState-wrapMode.html"
source_sha256: 9c26f63ebaf96ab3eca880931352fec8e4dee50c8461ef538652d58e55c97975
---

# [AnimationState](AnimationState.md).wrapMode

## Declaration

```csharp
public WrapMode wrapMode;
```

### Description

Wrapping mode of the animation.

By default wrapMode is initialized to the value set in the [Animation component's](../Manual/class-Animation.md) wrap mode.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        // Set the wrap mode of the walk animation to loop
        anim["Walk"].wrapMode = WrapMode.Loop;
    }
}
```
