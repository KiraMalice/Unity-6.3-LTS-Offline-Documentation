---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUtility.GetLinearFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUtility.GetLinearFormat.html"
source_sha256: cb408a34c5cd0d484f999d0a76e3dfe1509287a2d743838cf5272f813dfda555
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormatUtility](Experimental.Rendering.GraphicsFormatUtility.md).GetLinearFormat

## Declaration

```csharp
public static Experimental.Rendering.GraphicsFormat GetLinearFormat(Experimental.Rendering.GraphicsFormat format);
```

### Description

Returns the equivalent linear format of a GraphicsFormat. For example, this function returns kFormatR8G8B8A8\_UNorm if the input is kFormatR8G8B8A8\_SRGB. If the input GraphicsFormat is already linear, this function returns the input GraphicsFormat.
