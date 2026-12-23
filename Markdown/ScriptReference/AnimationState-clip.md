---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState-clip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState-clip.html"
source_sha256: 12c337a53a4819e3c40694abaff6244e707f31a0be059239dc93372809866a48
---

# [AnimationState](AnimationState.md).clip

## Declaration

```csharp
public AnimationClip clip;
```

### Description

The clip that is being played by this animation state.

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
