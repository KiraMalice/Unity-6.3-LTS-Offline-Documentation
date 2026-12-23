---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUtility.GetGraphicsFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUtility.GetGraphicsFormat.html"
source_sha256: 072a3ea70d8c4f4db7267daa128084d5633d7bdf2c319ff218d4ed510fdaf9e6
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormatUtility](Experimental.Rendering.GraphicsFormatUtility.md).GetGraphicsFormat

## Declaration

```csharp
public static Experimental.Rendering.GraphicsFormat GetGraphicsFormat(TextureFormat format,
bool isSRGB);
```

## Declaration

```csharp
public static Experimental.Rendering.GraphicsFormat GetGraphicsFormat(RenderTextureFormat format,
bool isSRGB);
```

## Declaration

```csharp
public static Experimental.Rendering.GraphicsFormat GetGraphicsFormat(RenderTextureFormat format,
RenderTextureReadWrite readWrite);
```

### Description

Translates RenderTextureFormat or TextureFormat into GraphicsFormat.

In Gamma [project color space](../Manual/LinearLighting.md), Unity returns a linear GraphicsFormat regardless of `isSRGB` and `readWrite`.
