---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteEditorExtension.GetSpriteID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteEditorExtension.GetSpriteID.html"
source_sha256: 57e6e0e49d16f15464329586ee7b6c2c93ac30168d1fec07d0f91b6ab172690b
---

# [SpriteEditorExtension](U2D.SpriteEditorExtension.md).GetSpriteID

## Declaration

```csharp
public static GUID GetSpriteID(Sprite sprite);
```

### Parameters

| Parameter | Description |
| --- | --- |
| sprite | The Sprite to query. |

### Returns

**GUID**
GUID stored in the Sprite.

### Description

Gets the Sprite's GUID.

During Sprite Asset generation, you can identify which SpriteRect was used to generate the Sprite. This is done by matching the GUID return from this method and SpriteRect.spriteID.
