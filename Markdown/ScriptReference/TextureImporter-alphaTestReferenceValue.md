---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporter-alphaTestReferenceValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporter-alphaTestReferenceValue.html"
source_sha256: 981c3aa3f1ad003d40f8b5b3fb726b99636a122d319a2db6253a69ed35f5196e
---

# [TextureImporter](TextureImporter.md).alphaTestReferenceValue

[Switch to Manual](../Manual/class-TextureImporter.md "Go to TextureImporter Component in the Manual")

## Declaration

```csharp
public float alphaTestReferenceValue;
```

### Description

Returns or assigns the alpha test reference value.

Returns the reference value (also known as the alpha cutoff) used to compute values needed to preserve alpha mipmap coverage on textures. A pixel is considered to be completely transparent when this value is greater than or equal to the pixel's alpha value. Always match the alpha cutoff value used in the alpha test to avoid unexpected results.
