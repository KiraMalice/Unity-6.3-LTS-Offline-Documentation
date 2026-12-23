---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCurve.GetKeys.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCurve.GetKeys.html"
source_sha256: 80e0ac9b49b41bab7b88fd45124882e41917ec1c41ea4e4472d9fd3a1efcd77f
---

# [AnimationCurve](AnimationCurve.md).GetKeys

## Declaration

```csharp
public void GetKeys(Span<Keyframe> keys);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keys | Keyframe array to copy the keys into. |

### Description

Get all keys defined in the AnimationCurve.

This lets you clear, add or remove any keys from the array.
If keys are not sorted by time, they will be automatically sorted on assignment.  
  
Note that the array is "by value", i.e. getting keys returns a copy of all keys.  
  
Additional resources: [Keyframe](Keyframe.md) struct, [AddKey](AnimationCurve.AddKey.md), [RemoveKey](AnimationCurve.RemoveKey.md) functions.

```csharp
using UnityEngine;
using Unity.Collections;

public class AnimCurveExample : MonoBehaviour
{
    public AnimationCurve curve;

    void Start()
    {
        curve = new AnimationCurve(new Keyframe(0, 0), new Keyframe(1, 1));
        var keys = new NativeArray<Keyframe>(curve.length, Allocator.Temp);
        curve.GetKeys(keys);
    }
}
```
