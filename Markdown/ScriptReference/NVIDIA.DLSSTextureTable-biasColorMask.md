---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSTextureTable-biasColorMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSTextureTable-biasColorMask.html"
source_sha256: 2a2c22a2f889de4800b0b500322a25566ed07001e3102514351951d357186a8e
---

# [DLSSTextureTable](NVIDIA.DLSSTextureTable.md).biasColorMask

## Declaration

```csharp
public Texture biasColorMask;
```

### Description

A mask, same size as colorInput, preferably of format R8\_UNORM that informs DLSS of possible moving pixels. If heavy ghosting is encountered, set pixels to this mask to fix the problem. This texture is optional.
