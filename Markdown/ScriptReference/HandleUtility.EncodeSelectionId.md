---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.EncodeSelectionId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.EncodeSelectionId.html"
source_sha256: ad5752138621fcf8c6738d33b411e436ff7b4c3a3beba84ddc634063ca9cb848
---

# [HandleUtility](HandleUtility.md).EncodeSelectionId

## Declaration

```csharp
public static Vector4 EncodeSelectionId(int pickingIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pickingIndex | The picking index to encode. For example, a picking index passed from [RenderPickingArgs.pickingIndex](RenderPickingArgs-pickingIndex.md)). |

### Returns

**Vector4**
The Vector4 `selectionId` value used for rendering.

### Description

Translates a single integer picking index into a Vector4 `selectionId` value. The Vector4 selectionId is used to render the picking render textures during picking rendering.

Additional resources: [HandleUtility.DecodeSelectionId](HandleUtility.DecodeSelectionId.md), [HandleUtility.RegisterRenderPickingCallback](HandleUtility.RegisterRenderPickingCallback.md).
