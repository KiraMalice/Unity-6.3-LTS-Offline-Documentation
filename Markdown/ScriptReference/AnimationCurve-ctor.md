---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCurve-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCurve-ctor.html"
source_sha256: a301d9f68db8e849cc92f8d40db423c5e93f714df2cb7869899a40e7e778cf41
---

# AnimationCurve Constructor

## Declaration

```csharp
public AnimationCurve(params Keyframe[] keys);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keys | An array of Keyframes used to define the curve. |

### Description

Creates an animation curve from an arbitrary number of keyframes.

This creates a curve from variable number of [Keyframe](Keyframe.md) parameters. If you want to create curve
from an array of keyframes, create an empty curve and assign [keys](AnimationCurve-keys.md) property.

```csharp
using UnityEngine;
using System.Collections;

public class AnimCurveExample : MonoBehaviour
{
    public AnimationCurve curve;

    void Start()
    {
        curve = new AnimationCurve(new Keyframe(0, 0), new Keyframe(1, 1));
        curve.preWrapMode = WrapMode.PingPong;
        curve.postWrapMode = WrapMode.PingPong;
    }

    void Update()
    {
        transform.position = new Vector3(transform.position.x, curve.Evaluate(Time.time), transform.position.z);
    }
}
```

---

## Declaration

```csharp
public AnimationCurve();
```

### Description

Creates an empty animation curve.
