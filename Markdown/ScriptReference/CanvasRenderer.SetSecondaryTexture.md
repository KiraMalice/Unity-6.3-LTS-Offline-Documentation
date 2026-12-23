---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CanvasRenderer.SetSecondaryTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CanvasRenderer.SetSecondaryTexture.html"
source_sha256: 0f2caa79cca59c17047572a8560da66b9d58c40870e10c9e5efeb721b903c009
---

# [CanvasRenderer](CanvasRenderer.md).SetSecondaryTexture

## Declaration

```csharp
public void SetSecondaryTexture(int index,
string name,
Texture2D texture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index in the secondary texture array of this renderer where to set data. |
| name | The shader property name associated with the secondary texture. |
| texture | The secondary texture usable by this renderer in a shader. |

### Description

Sets the secondary texture usable by this renderer at the specified index with the specified shader property name.
