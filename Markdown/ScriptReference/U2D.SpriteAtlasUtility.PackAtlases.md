---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteAtlasUtility.PackAtlases.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteAtlasUtility.PackAtlases.html"
source_sha256: 614d2f62b8fc8161148f5d74b7471ba7e574217fe2dff6e70a9a6698818dc8ce
---

# [SpriteAtlasUtility](U2D.SpriteAtlasUtility.md).PackAtlases

## Declaration

```csharp
public static void PackAtlases(SpriteAtlas[] atlases,
BuildTarget target,
bool canCancel);
```

### Parameters

| Parameter | Description |
| --- | --- |
| target | The target build platform. |
| atlases | An array containing the atlases to pack. |
| canCancel | Whether the user can cancel the operation. |

### Description

Pack all the provided [SpriteAtlas](U2D.SpriteAtlas.md) for the particular [BuildTarget](BuildTarget.md).
