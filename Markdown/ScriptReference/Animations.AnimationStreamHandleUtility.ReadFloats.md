---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStreamHandleUtility.ReadFloats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStreamHandleUtility.ReadFloats.html"
source_sha256: b6f60d3add8ded9f44c184a6f5b4a067d66cddcbd02ca8cbec9c12bf319a7a1c
---

# [AnimationStreamHandleUtility](Animations.AnimationStreamHandleUtility.md).ReadFloats

## Declaration

```csharp
public static void ReadFloats(Animations.AnimationStream stream,
NativeArray<PropertyStreamHandle> handles,
NativeArray<float> buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream. |
| handles | The PropertyStreamHandle array to read from. |
| buffer | The buffer that stores float values. |

### Description

Reads float properties from the PropertyStreamHandle array (handles) and stores the floats in the provided buffer. The buffer must have enough allocated space to store all values.
