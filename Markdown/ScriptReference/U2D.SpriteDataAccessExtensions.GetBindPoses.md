---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteDataAccessExtensions.GetBindPoses.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteDataAccessExtensions.GetBindPoses.html"
source_sha256: 00cba4605e65d35bce6600df2a6ab1d7e0a7e9239d3b043adf4693fdc9fa810c
---

# [SpriteDataAccessExtensions](U2D.SpriteDataAccessExtensions.md).GetBindPoses

## Declaration

```csharp
public static NativeArray<Matrix4x4> GetBindPoses(Sprite sprite);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sprite | The sprite to retrieve the bind pose from. |

### Returns

**NativeArray<Matrix4x4>**
A list of bind poses for this sprite. There is no need to dispose the returned NativeArray.

### Description

Returns an array of BindPoses.

Use this to animate the Sprite at runtime. Or write to it during bind pose editing.
