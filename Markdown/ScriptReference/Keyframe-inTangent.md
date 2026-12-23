---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Keyframe-inTangent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Keyframe-inTangent.html"
source_sha256: e31b99675f2c981a8146a6f6770da33cc4883755c8c372e8b05f38319d8a0f16
---

# [Keyframe](Keyframe.md).inTangent

## Declaration

```csharp
public float inTangent;
```

### Description

Sets the incoming tangent for this key. The incoming tangent affects the slope of the curve from the previous key to this key.

The incoming tangent matches the incoming slope of the curve. A positive value for [inTangent](Keyframe-inTangent.md) results in a downward tangent, while a negative value results in an upward tangent.  
  
Additional resources: [outTangent](Keyframe-outTangent.md).

```csharp
using UnityEngine;

public class KeyFrameTangentExample : MonoBehaviour
{
    AnimationCurve  animCurve = null;

    void Start()
    {
        Keyframe[] ks = new Keyframe[3];

        ks[0] = new Keyframe(0f, 0f);
        ks[0].inTangent = 5f;    // -5 units on the vertical axis for 1 unit on the horizontal axis.

        ks[1] = new Keyframe(4f, 0f);
        ks[1].inTangent = 0f;    // straight

        ks[2] = new Keyframe(6f, 0f);
        ks[2].inTangent = -5f;    // +5 units on the vertical axis for 1 unit on the horizontal axis.

        animCurve = new AnimationCurve(ks);
    }

    void Update()
    {
        if (animCurve != null)
            transform.position = new Vector3(Time.time, animCurve.Evaluate(Time.time), 0f);
    }
}
```
