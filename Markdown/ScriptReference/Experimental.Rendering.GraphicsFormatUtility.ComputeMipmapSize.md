---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUtility.ComputeMipmapSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUtility.ComputeMipmapSize.html"
source_sha256: 7b7cd891c69def5e40791df8819d8b75e419f60850eae225ab48ff7b39349653
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormatUtility](Experimental.Rendering.GraphicsFormatUtility.md).ComputeMipmapSize

## Declaration

```csharp
public static uint ComputeMipmapSize(int width,
int height,
Experimental.Rendering.GraphicsFormat format);
```

## Declaration

```csharp
public static uint ComputeMipmapSize(int width,
int height,
int depth,
Experimental.Rendering.GraphicsFormat format);
```

## Declaration

```csharp
public static uint ComputeMipmapSize(int width,
int height,
TextureFormat format);
```

## Declaration

```csharp
public static uint ComputeMipmapSize(int width,
int height,
int depth,
TextureFormat format);
```

### Description

Computes the memory size in bytes for a single mipmap.
