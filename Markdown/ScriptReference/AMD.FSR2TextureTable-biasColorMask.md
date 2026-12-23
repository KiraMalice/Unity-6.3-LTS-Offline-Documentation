---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AMD.FSR2TextureTable-biasColorMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AMD.FSR2TextureTable-biasColorMask.html"
source_sha256: cafb570d32d3b21a5c93ee12b969b3962b4ef409ec24a36cb34db15f9eea8af7
---

# [FSR2TextureTable](AMD.FSR2TextureTable.md).biasColorMask

## Declaration

```csharp
public Texture biasColorMask;
```

### Description

A mask, same size as colorInput, preferably of format R8\_UNORM that informs FSR2 of possible moving pixels. If heavy ghosting is encountered, set pixels to this mask to fix the problem. This texture is optional.
