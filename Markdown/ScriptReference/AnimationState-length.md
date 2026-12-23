---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState-length.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState-length.html"
source_sha256: 0296660baa72459b7e41b6d3087638e742fd750342a6ae6b2cfb1cedcf54b3a8
---

# [AnimationState](AnimationState.md).length

## Declaration

```csharp
public float length;
```

### Description

The length of the animation clip in seconds.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        // Print the length of the walk animation in seconds
        print(anim["Walk"].length);
    }
}
```
