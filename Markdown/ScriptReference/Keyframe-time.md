---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Keyframe-time.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Keyframe-time.html"
source_sha256: 262346eb2b1992d8e7e612b82fad8a27f514542139fe76403ccbf7a75a4b0a67
---

# [Keyframe](Keyframe.md).time

## Declaration

```csharp
public float time;
```

### Description

The time of the keyframe.

In a 2D graph you could think of this as the x-value.  
  
Additional resources: [value](Keyframe-value.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        AnimationCurve curve = AnimationCurve.Linear(0, 0, 5, 5);
        // Extract the time from the first keyframe of a curve
        Debug.Log(curve[0].time);
    }
}
```
