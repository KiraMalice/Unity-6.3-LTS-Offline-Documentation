---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AnimationCurve-keys.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AnimationCurve-keys.html"
source_sha256: d7144418d6a10a87310a0622f634043769dd420c316eb1561f962419d3ba1b8b
---

# [AnimationCurve](AnimationCurve.md).keys

## Declaration

```csharp
public Keyframe[] keys;
```

### Description

All keys defined in the animation curve.

This lets you clear, add or remove any keys from the array.
If keys are not sorted by time, they will be automatically sorted on assignment.  
  
Note that the array is "by value", i.e. getting keys returns a copy of all keys
and setting keys copies them into the curve.  
  
Additional resources: [Keyframe](Keyframe.md) struct, [AddKey](AnimationCurve.AddKey.md), [RemoveKey](AnimationCurve.RemoveKey.md) functions.
