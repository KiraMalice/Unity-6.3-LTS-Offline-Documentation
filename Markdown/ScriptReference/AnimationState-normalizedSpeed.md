---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationState-normalizedSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationState-normalizedSpeed.html"
source_sha256: 6e7afaae96e1e3acccc02976e64dd2afe8f3e4df660b70d277d19b67ef2b1913
---

# [AnimationState](AnimationState.md).normalizedSpeed

## Declaration

```csharp
public float normalizedSpeed;
```

### Description

The normalized playback speed.

This is most commonly used to synchronize playback speed when blending between two animations.
In most cases it is easier and better to use [Animation Layer syncing](../Manual/AnimationLayers.md) instead.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Animation anim;

    void Start()
    {
        anim = GetComponent<Animation>();
        anim["Run"].normalizedSpeed = anim["Walk"].normalizedSpeed;
    }
}
```
