---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUtility.IsHDRFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUtility.IsHDRFormat.html"
source_sha256: 6d98ed45bebabb178f3c58078bcc3027e57e7f9b01767a3022bdf2ce3f9c6067
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormatUtility](Experimental.Rendering.GraphicsFormatUtility.md).IsHDRFormat

## Declaration

```csharp
public static bool IsHDRFormat(Experimental.Rendering.GraphicsFormat format);
```

## Declaration

```csharp
public static bool IsHDRFormat(TextureFormat format);
```

### Description

Returns true if the format is capable of representing HDR data. Returns false otherwise.

Formats able to represent values beyond the typical LDR limit of 1.0f should return true.
Note that some formats that do not qualify as HDR according to this function are able to represent a slightly larger range (like (-0.75 to 1.25) than what is usual for LDR formats. Identify these "Extended Range" formats with GraphicsFormatUtility.IsXRFormat.
Additional resources: [GraphicsFormatUtility.IsXRFormat](Experimental.Rendering.GraphicsFormatUtility.IsXRFormat.md).
