---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.DLSSTextureTable-colorOutput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.DLSSTextureTable-colorOutput.html"
source_sha256: 93348f2f3cbd5a06ff6a09bb13f99e28ca31e83ace7acd7c65769d0b83c9bc29
---

# [DLSSTextureTable](NVIDIA.DLSSTextureTable.md).colorOutput

## Declaration

```csharp
public Texture colorOutput;
```

### Description

The output color buffer to write the upsampling result for [DLSSContext](NVIDIA.DLSSContext.md). This must be large enough to fit in the output rect specified in the command. This texture is mandatory and you must set it to a non-null value.
