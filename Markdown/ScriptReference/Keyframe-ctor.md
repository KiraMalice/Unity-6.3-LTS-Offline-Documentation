---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Keyframe-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Keyframe-ctor.html"
source_sha256: 75c4bfdb58629bc95f268ec2aa986657eafad81c7c41786abe4087008c59e9ec
---

# Keyframe Constructor

## Declaration

```csharp
public Keyframe(float time,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | [Keyframe.time](Keyframe-time.md) of the Keyframe. |
| value | [Keyframe.value](Keyframe-value.md) of the Keyframe. |

### Description

Creates a keyframe with a [Keyframe.weightedMode](Keyframe-weightedMode.md) defaulting to [WeightedMode.None](WeightedMode.None.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Make a GameObject follow a sine function.
    // Over the X and Y axis.

    AnimationCurve anim;
    Keyframe[] ks;

    void Start()
    {
        ks = new Keyframe[50];
        for (var i = 0; i < ks.Length; i++)
        {
            ks[i] = new Keyframe(i, Mathf.Sin(i));
        }
        anim = new AnimationCurve(ks);
    }

    void Update()
    {
        transform.position = new Vector3(Time.time, anim.Evaluate(Time.time), 0);
    }
}
```

---

## Declaration

```csharp
public Keyframe(float time,
float value,
float inTangent,
float outTangent);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | [Keyframe.time](Keyframe-time.md) of the Keyframe. |
| value | [Keyframe.value](Keyframe-value.md) of the Keyframe. |
| inTangent | [Keyframe.inTangent](Keyframe-inTangent.md) value for this Keyframe. |
| outTangent | [Keyframe.outTangent](Keyframe-outTangent.md) value for this Keyframe. |

### Description

Creates a keyframe with a [Keyframe.weightedMode](Keyframe-weightedMode.md) defaulting to [WeightedMode.None](WeightedMode.None.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Make a GameObject follow a sine function.
    // Over the X and Y axis.

    AnimationCurve anim;
    Keyframe[] ks;

    void Start()
    {
        ks = new Keyframe[50];
        for (var i = 0; i < ks.Length; i++)
        {
            ks[i] = new Keyframe(i, Mathf.Sin(i), 90f, 90f);
        }
        anim = new AnimationCurve(ks);
    }

    void Update()
    {
        transform.position = new Vector3(Time.time, anim.Evaluate(Time.time), 0);
    }
}
```

---

## Declaration

```csharp
public Keyframe(float time,
float value,
float inTangent,
float outTangent,
float inWeight,
float outWeight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| time | [Keyframe.time](Keyframe-time.md) of the Keyframe. |
| value | [Keyframe.value](Keyframe-value.md) of the Keyframe. |
| inTangent | [Keyframe.inTangent](Keyframe-inTangent.md) value for this Keyframe. |
| outTangent | [Keyframe.outTangent](Keyframe-outTangent.md) value for this Keyframe. |
| inWeight | [Keyframe.inWeight](Keyframe-inWeight.md) value for this Keyframe. |
| outWeight | [Keyframe.outWeight](Keyframe-outWeight.md) value for this Keyframe. |

### Description

Creates a keyframe with a [Keyframe.weightedMode](Keyframe-weightedMode.md) defaulting to [WeightedMode.Both](WeightedMode.Both.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Make a GameObject follow a sine function.
    // Over the X and Y axis.

    AnimationCurve anim;
    Keyframe[] ks;

    void Start()
    {
        ks = new Keyframe[50];
        for (var i = 0; i < ks.Length; i++)
        {
            ks[i] = new Keyframe(i, Mathf.Sin(i), 0f, 0f, 0f, 0f);
        }
        anim = new AnimationCurve(ks);
    }

    void Update()
    {
        transform.position = new Vector3(Time.time, anim.Evaluate(Time.time), 0f);
    }
}
```
