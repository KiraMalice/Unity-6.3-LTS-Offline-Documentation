---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Animations.AnimationStreamHandleUtility.WriteFloats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Animations.AnimationStreamHandleUtility.WriteFloats.html"
source_sha256: 5ecfb017637a4229a69e0aafadaad67a99692d5e09f9c09433c5be9d8c1a671c
---

# [AnimationStreamHandleUtility](Animations.AnimationStreamHandleUtility.md).WriteFloats

## Declaration

```csharp
public static void WriteFloats(Animations.AnimationStream stream,
NativeArray<PropertyStreamHandle> handles,
NativeArray<float> buffer,
bool useMask);
```

### Parameters

| Parameter | Description |
| --- | --- |
| stream | The animation stream. |
| handles | The PropertyStreamHandle array to write to. |
| buffer | The buffer of float properties. |
| useMask | Set to true to write new values if the matching stream handles have not already been modified. |

### Description

Writes float properties from the buffer to the PropertyStreamHandle array (handles).
