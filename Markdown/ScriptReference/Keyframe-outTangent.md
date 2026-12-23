---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Keyframe-outTangent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Keyframe-outTangent.html"
source_sha256: 3e6d3f7e507cacfe0b45645b84785a7186a1d6bd6840f596b2e9bae4d19d12eb
---

# [Keyframe](Keyframe.md).outTangent

## Declaration

```csharp
public float outTangent;
```

### Description

Sets the outgoing tangent for this key. The outgoing tangent affects the slope of the curve from this key to the next key.

The outgoing tangent matches the outgoing slope of the curve. A positive value for [outTangent](Keyframe-outTangent.md) results in an upward tangent, while a negative value results in a downward tangent.  
  
Additional resources: [inTangent](Keyframe-inTangent.md).

```csharp
using UnityEngine;

public class KeyFrameTangentExample : MonoBehaviour
{
    AnimationCurve  animCurve = null;

    void Start()
    {
        Keyframe[] ks = new Keyframe[3];

        ks[0] = new Keyframe(0f, 0f);
        ks[0].outTangent = 5f;    // +5 units on the vertical axis for 1 unit on the horizontal axis.

        ks[1] = new Keyframe(4f, 0f);
        ks[1].outTangent = 0f;    // straight

        ks[2] = new Keyframe(6f, 0f);
        ks[2].outTangent = -5f;    // -5 units on the vertical axis for 1 unit on the horizontal axis.

        animCurve = new AnimationCurve(ks);
    }

    void Update()
    {
        if (animCurve != null)
            transform.position = new Vector3(Time.time, animCurve.Evaluate(Time.time), 0f);
    }
}
```
