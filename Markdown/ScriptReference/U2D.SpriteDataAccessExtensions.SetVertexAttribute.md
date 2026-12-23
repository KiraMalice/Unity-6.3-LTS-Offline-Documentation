---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteDataAccessExtensions.SetVertexAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteDataAccessExtensions.SetVertexAttribute.html"
source_sha256: 35ab58485d35ba179b9cc347cb90bb994c18b99f7877bcf7b257bc3db49515e4
---

# [SpriteDataAccessExtensions](U2D.SpriteDataAccessExtensions.md).SetVertexAttribute

## Declaration

```csharp
public static void SetVertexAttribute(Sprite sprite,
Rendering.VertexAttribute channel,
NativeArray<T> src);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | The list of values for this specific VertexAttribute channel. The array must be disposed of by the caller. |

### Description

Sets a specific channel of the VertexAttribute.

See [GetVertexAttribute](U2D.SpriteDataAccessExtensions.GetVertexAttribute.md).
