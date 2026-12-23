---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStreamHandleUtility.WriteInts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStreamHandleUtility.WriteInts.html"
source_sha256: ee075382adf301b4dcad6d99d82e9c212664834f901e742921d63f1437e0de6a
---

# [AnimationStreamHandleUtility](Animations.AnimationStreamHandleUtility.md).WriteInts

## Declaration

```csharp
public static void WriteInts(Animations.AnimationStream stream,
NativeArray<PropertyStreamHandle> handles,
NativeArray<int> buffer,
bool useMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream. |
| handles | The PropertyStreamHandle array to write to. |
| buffer | The buffer of integer properties. |
| useMask | Set to true to write new values if the matching stream handles have not already been modified. |

### Description

Write integers from buffer to property stream handles.
