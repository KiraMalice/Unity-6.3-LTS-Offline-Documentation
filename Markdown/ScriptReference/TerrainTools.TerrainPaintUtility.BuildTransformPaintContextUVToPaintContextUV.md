---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainTools.TerrainPaintUtility.BuildTransformPaintContextUVToPaintContextUV.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainTools.TerrainPaintUtility.BuildTransformPaintContextUVToPaintContextUV.html"
source_sha256: 125eea2a4b7d123e56803072327a39fed779b6cc90022fe4cee451d39a869bd1
---

# [TerrainPaintUtility](TerrainTools.TerrainPaintUtility.md).BuildTransformPaintContextUVToPaintContextUV

## Declaration

```csharp
public static void BuildTransformPaintContextUVToPaintContextUV(TerrainTools.PaintContext src,
TerrainTools.PaintContext dst,
out Vector4 scaleOffset);
```

### Parameters

| Parameter | Description |
| --- | --- |
| src | Source PaintContext. |
| dst | Destination PaintContext. |
| scaleOffset | ScaleOffset transform. |

### Description

Builds a Scale & Offset transform to convert between one PaintContext's UV space and another PaintContext's UV space.

This method provides functionality that you can use when you must perform tasks such as rendering to one PaintContext when reading a texture from another PaintContext.
You can apply the returned transform to convert the UVs from one PaintContext to another.  
  
 The returned scaleOffset vector is in the same format as used by the TEX\_TRANSFORM macro:  
`dstUV.uv = srcUV.uv * scaleOffset.xy + scaleOffset.zw`
