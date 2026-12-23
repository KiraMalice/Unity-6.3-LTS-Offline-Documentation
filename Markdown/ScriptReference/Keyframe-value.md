---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Keyframe-value.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Keyframe-value.html"
source_sha256: 8a30b882a5b1b420093ee7e70c45d121ff477a03ca23c80cedc668e53a6bf6f9
---

# [Keyframe](Keyframe.md).value

## Declaration

```csharp
public float value;
```

### Description

The value of the curve at keyframe.

In a 2D graph you could think of this as the y-value.  
  
Additional resources: [time](Keyframe-time.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void Start()
    {
        AnimationCurve curve = AnimationCurve.Linear(0, 0, 5, 5);
        // Extract the time from the first keyframe of a curve
        Debug.Log(curve[0].value);
    }
}
```
