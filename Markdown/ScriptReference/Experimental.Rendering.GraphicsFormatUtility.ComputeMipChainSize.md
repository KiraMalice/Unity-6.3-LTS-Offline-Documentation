---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUtility.ComputeMipChainSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUtility.ComputeMipChainSize.html"
source_sha256: 9fa1445048571ff675142500da342e7ce6818a1765c251ce5d71e8079cd216ea
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormatUtility](Experimental.Rendering.GraphicsFormatUtility.md).ComputeMipChainSize

## Declaration

```csharp
public static uint ComputeMipChainSize(int width,
int height,
Experimental.Rendering.GraphicsFormat format,
int mipCount = -1);
```

## Declaration

```csharp
public static uint ComputeMipChainSize(int width,
int height,
TextureFormat format,
int mipCount = -1);
```

## Declaration

```csharp
public static uint ComputeMipChainSize(int width,
int height,
int depth,
Experimental.Rendering.GraphicsFormat format,
int mipCount = -1);
```

## Declaration

```csharp
public static uint ComputeMipChainSize(int width,
int height,
int depth,
TextureFormat format,
int mipCount = -1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mipCount | Total number of mip levels to calculate. A value of -1 means Unity calculates the entire mip chain. |

### Description

Computes the memory size in bytes for a chain of mipmaps.
