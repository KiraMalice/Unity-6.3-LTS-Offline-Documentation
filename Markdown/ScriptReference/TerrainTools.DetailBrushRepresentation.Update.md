---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.DetailBrushRepresentation.Update.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.DetailBrushRepresentation.Update.html"
source_sha256: b3e784e303ac782744ff9e6d17fb91edf6d1887bbb35522e4b05fb18e954856c
---

# [DetailBrushRepresentation](TerrainTools.DetailBrushRepresentation.md).Update

## Declaration

```csharp
public void Update(Texture2D brushTex,
int size,
bool forceUpdate);
```

### Parameters

| Parameter | Description |
| --- | --- |
| brushTex | The brush mask. |
| size | The size of the brush. |
| forceUpdate | When the value is true, Unity forces the DetailBrushRepresentation to always update. Otherwise, Unity updates the DetailBrushRepresentation only when the brush mask's texture or size changes. |

### Description

Updates the DetailBrushRepresentation's data.
