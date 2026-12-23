---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUtility.IsAlphaTestFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUtility.IsAlphaTestFormat.html"
source_sha256: 351709ade30758bdf6fa856fec6be0e7cc77bf144e1a47c7f7049548c9625e29
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormatUtility](Experimental.Rendering.GraphicsFormatUtility.md).IsAlphaTestFormat

## Declaration

```csharp
public static bool IsAlphaTestFormat(Experimental.Rendering.GraphicsFormat format);
```

## Declaration

```csharp
public static bool IsAlphaTestFormat(TextureFormat format);
```

### Description

Returns true if the format has an alpha component with only 1 or 2 bits. Returns false otherwise.
