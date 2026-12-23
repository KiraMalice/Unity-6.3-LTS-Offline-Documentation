---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Texture-desiredTextureMemory.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Texture-desiredTextureMemory.html"
source_sha256: c06ba1b7fd9cbdefc3a2bb33df84bee7cec2feed5461dca6cde9aaf41efbcdab
---

# [Texture](Texture.md).desiredTextureMemory

## Declaration

```csharp
public static ulong desiredTextureMemory;
```

### Description

The total amount of texture memory, in bytes, that Unity would use if no constraints are applied.

The `desiredTextureMemory` property provides the total amount of texture memory, in bytes, that Unity would use if no constraints, such as the [Texture memory budget](../Manual/TextureStreaming-configure.md#memory-budget.html), were applied. This value accounts for the memory used by all requested mipmap levels, whether set automatically by Unity or manually by the user. The desired memory matches the used memory until the memory budget is exceeded. Once exceeded, this value can surpass [Texture.targetTextureMemory](Texture-targetTextureMemory.md) as additional memory is required to fulfill all requests.
