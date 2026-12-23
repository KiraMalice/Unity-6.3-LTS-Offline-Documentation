---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Keyframe-inWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Keyframe-inWeight.html"
source_sha256: 602884a4f5ad0cb90c4c0a80ee45327d3176dc7f28b01cf8dad3548e7ab148c3
---

# [Keyframe](Keyframe.md).inWeight

## Declaration

```csharp
public float inWeight;
```

### Description

Sets the incoming weight for this key. The incoming weight affects the slope of the curve from the previous key to this key.

The weight is a value between 0 and 1. Set [weightedMode](Keyframe-weightedMode.md) to [WeightedMode.In](WeightedMode.In.md) or [WeightedMode.Both](WeightedMode.Both.md) to include weight when calculating the slope of the incoming curve.  
  
Additional resources: [outWeight](Keyframe-outWeight.md).

```csharp
using UnityEngine;

public class KeyFrameWeightExample : MonoBehaviour
{
    AnimationCurve  animCurve = null;

    void Start()
    {
        Keyframe[] ks = new Keyframe[3];

        ks[0] = new Keyframe(0f, 0f);
        ks[0].weightedMode = WeightedMode.In;
        ks[0].inWeight = 0.5f;

        ks[1] = new Keyframe(4f, 0f);
        ks[1].weightedMode = WeightedMode.In;
        ks[1].inWeight = 0f;    // Zero weight.  The segment will be linear if previous keyframe outWeight is also zero.

        ks[2] = new Keyframe(6f, 0f);
        ks[2].weightedMode = WeightedMode.In;
        ks[2].inWeight = 1f / 3f;    // 1/3 is the default weight in WeightedMode.None weightedMode.

        animCurve = new AnimationCurve(ks);
    }

    void Update()
    {
        if (animCurve != null)
            transform.position = new Vector3(Time.time, animCurve.Evaluate(Time.time), 0f);
    }
}
```
