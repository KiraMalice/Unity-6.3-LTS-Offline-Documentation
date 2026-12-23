---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CanvasRenderer.SetMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CanvasRenderer.SetMaterial.html"
source_sha256: 933d2a0990d4a814b755c9c1d401507de76f32325e89ab33186352fffe4244fc
---

# [CanvasRenderer](CanvasRenderer.md).SetMaterial

## Declaration

```csharp
public void SetMaterial(Material material,
int index);
```

## Declaration

```csharp
public void SetMaterial(Material material,
Texture texture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | Material for rendering. |
| texture | Material texture overide. |
| index | Material index. |

### Description

Set the material for the canvas renderer. If a texture is specified then it will be used as the 'MainTex' instead of the material's 'MainTex'.
Additional resources: [CanvasRenderer.materialCount](CanvasRenderer-materialCount.md), [CanvasRenderer.SetTexture](CanvasRenderer.SetTexture.md).
