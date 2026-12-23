---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationSceneHandleUtility.ReadFloats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationSceneHandleUtility.ReadFloats.html"
source_sha256: bffabdd7420a5c820045476ef913e1e59546deea81eb749cf4e7625d8b69772a
---

# [AnimationSceneHandleUtility](Animations.AnimationSceneHandleUtility.md).ReadFloats

## Declaration

```csharp
public static void ReadFloats(Animations.AnimationStream stream,
NativeArray<PropertySceneHandle> handles,
NativeArray<float> buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream. |
| handles | The PropertySceneHandle array to read from. |
| buffer | The buffer that stores float values. |

### Description

Reads float properties from the PropertySceneHandle array (handles) and stores the floats in the provided buffer. The buffer must have enough allocated space to store all values.
