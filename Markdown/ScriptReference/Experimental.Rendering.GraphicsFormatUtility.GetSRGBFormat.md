---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsFormatUtility.GetSRGBFormat.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsFormatUtility.GetSRGBFormat.html"
source_sha256: fb1b263803e4c4b421249a22b2a39485bc8a87292591d2ce5be0411ac6ec39d1
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsFormatUtility](Experimental.Rendering.GraphicsFormatUtility.md).GetSRGBFormat

## Declaration

```csharp
public static Experimental.Rendering.GraphicsFormat GetSRGBFormat(Experimental.Rendering.GraphicsFormat format);
```

### Description

Returns the equivalent sRGB format of a GraphicsFormat. For example, this function returns kFormatR8G8B8A8\_SRGB if the input is kFormatR8G8B8A8\_UNorm. If the input GraphicsFormat is already sRGB, this function returns the input GraphicsFormat. If there is no equivalent sRGB format, this function returns the input GraphicsFormat.
