---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCurve.SetKeys.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCurve.SetKeys.html"
source_sha256: 169179da1f637c06136473c5b383021f3bf50a238cf9c767f352a6ed4d458e5b
---

# [AnimationCurve](AnimationCurve.md).SetKeys

## Declaration

```csharp
public void SetKeys(ReadOnlySpan<Keyframe> keys);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keys | Keyframe array to assign to the AnimationCurve. |

### Description

Set all keys defined in the AnimationCurve.

This lets you clear, add or remove any keys from the array.
If keys are not sorted by time, they will be automatically sorted on assignment.  
  
Note that the array is "by value", i.e. setting keys copies them into the curve.  
  
Additional resources: [Keyframe](Keyframe.md) struct, [AddKey](AnimationCurve.AddKey.md), [RemoveKey](AnimationCurve.RemoveKey.md) functions.

```csharp
using UnityEngine;
using Unity.Collections;

public class AnimCurveExample : MonoBehaviour
{
    public AnimationCurve curve;

    void Start()
    {
        curve = new AnimationCurve();
        var keys = new NativeArray<Keyframe>(2, Allocator.Temp);
        keys[0] = new Keyframe(0, 0);
        keys[1] = new Keyframe(1, 1); 
        curve.SetKeys(keys);
    }
}
```
