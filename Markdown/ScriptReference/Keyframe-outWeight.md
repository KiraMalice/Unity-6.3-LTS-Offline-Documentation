---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Keyframe-outWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Keyframe-outWeight.html"
source_sha256: 889b6b6c8b46dec72efdd7478666e01a55ff555f1f73adc3ef92453c75c3583b
---

# [Keyframe](Keyframe.md).outWeight

## Declaration

```csharp
public float outWeight;
```

### Description

Sets the outgoing weight for this key. The outgoing weight affects the slope of the curve from this key to the next key.

The weight is a value between 0 and 1. Set [weightedMode](Keyframe-weightedMode.md) to [WeightedMode.Out](WeightedMode.Out.md) or [WeightedMode.Both](WeightedMode.Both.md) to include weight when calculating the slope of the outgoing curve.  
  
Additional resources: [inWeight](Keyframe-inWeight.md).

```csharp
using UnityEngine;

public class KeyFrameWeightExample : MonoBehaviour
{
    AnimationCurve  animCurve = null;

    void Start()
    {
        Keyframe[] ks = new Keyframe[3];

        ks[0] = new Keyframe(0f, 0f);
        ks[0].weightedMode = WeightedMode.Out;
        ks[0].outWeight = 0.5f;

        ks[1] = new Keyframe(4f, 0f);
        ks[1].weightedMode = WeightedMode.Out;
        ks[1].outWeight = 0f;    // Zero weight.  The segment will be linear if next keyframe inWeight is also zero.

        ks[2] = new Keyframe(6f, 0f);
        ks[2].weightedMode = WeightedMode.Out;
        ks[2].outWeight = 1f / 3f;    // 1/3 is the default weight in WeightedMode.None weightedMode.

        animCurve = new AnimationCurve(ks);
    }

    void Update()
    {
        if (animCurve != null)
            transform.position = new Vector3(Time.time, animCurve.Evaluate(Time.time), 0f);
    }
}
```
