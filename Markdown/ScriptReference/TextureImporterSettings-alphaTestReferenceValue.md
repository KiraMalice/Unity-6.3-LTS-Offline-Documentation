---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TextureImporterSettings-alphaTestReferenceValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TextureImporterSettings-alphaTestReferenceValue.html"
source_sha256: 9f61d5e84f50039a9ae4039f75d62785fe391ed5f45365228a235a0e193e7107
---

# [TextureImporterSettings](TextureImporterSettings.md).alphaTestReferenceValue

## Declaration

```csharp
public float alphaTestReferenceValue;
```

### Description

Returns or assigns the alpha test reference value.

Returns the reference value (also known as the alpha cutoff) used to compute values needed to preserve alpha mipmap coverage on textures. A pixel is considered to be completely transparent when this value is greater than or equal to the pixel's alpha value. Always match the alpha cutoff value used in the alpha test to avoid unexpected results.
