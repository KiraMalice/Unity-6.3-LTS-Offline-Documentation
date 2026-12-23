---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState-blendMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState-blendMode.html"
source_sha256: d4973bd773bf9afd16e7fd7c316bfc9536a10ab374347764891241ac536e0ae8
---

# [AnimationState](AnimationState.md).blendMode

## Declaration

```csharp
public AnimationBlendMode blendMode;
```

### Description

Which blend mode should be used?

```csharp
using UnityEngine;
using System.Collections;

public class ExampleScript : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        // Set the leanLeft animation to blend additively
        anim["leanLeft"].blendMode = AnimationBlendMode.Additive;
    }
}
```
