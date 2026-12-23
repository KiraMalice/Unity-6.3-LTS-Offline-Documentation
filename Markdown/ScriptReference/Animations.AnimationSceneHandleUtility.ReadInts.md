---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationSceneHandleUtility.ReadInts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationSceneHandleUtility.ReadInts.html"
source_sha256: 6847dffb87b8b7bc0e80689ec4b2639be8578ba25f20223b09e81c5817ef2ad9
---

# [AnimationSceneHandleUtility](Animations.AnimationSceneHandleUtility.md).ReadInts

## Declaration

```csharp
public static void ReadInts(Animations.AnimationStream stream,
NativeArray<PropertySceneHandle> handles,
NativeArray<int> buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream. |
| handles | The PropertySceneHandle array to read from. |
| buffer | The buffer that stores integer values. |

### Description

Reads integer properties from the PropertySceneHandle array (handles) and stores the integers in the provided buffer. The buffer must have enough allocated space to store all values.
