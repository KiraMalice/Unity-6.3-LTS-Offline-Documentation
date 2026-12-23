---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStreamHandleUtility.ReadInts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStreamHandleUtility.ReadInts.html"
source_sha256: 796f51a289e14431c4f9adb3561f422249052eadc6a8b40144e652bdf124259b
---

# [AnimationStreamHandleUtility](Animations.AnimationStreamHandleUtility.md).ReadInts

## Declaration

```csharp
public static void ReadInts(Animations.AnimationStream stream,
NativeArray<PropertyStreamHandle> handles,
NativeArray<int> buffer);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream. |
| handles | The PropertyStreamHandle array to read from. |
| buffer | The buffer that stores integer values. |

### Description

Reads integer properties from the PropertyStreamHandle array (handles) and stores the integers in the provided buffer. The buffer must have enough allocated space to store all values.
