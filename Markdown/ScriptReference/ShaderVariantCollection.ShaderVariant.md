---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderVariantCollection.ShaderVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderVariantCollection.ShaderVariant.html"
source_sha256: f799606ddf7a1dd550ff1cf410573ae160b9ea138997def3d015f2357dc70119
---

# ShaderVariant

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Identifies a specific variant of a shader.

In Unity, many shaders internally have multiple "variants", to account for different light modes, lightmaps, shadows and so on. These variants are indentified by a shader pass type, and a set of shader keywords. See [ShaderVariantCollection](ShaderVariantCollection.md).  
  
Note that creating a ShaderVariant will throw an ArgumentException if shader is null, pass type does not exist or variant with the passed keywords is not found.

### Properties

| Property | Description |
| --- | --- |
| [keywords](ShaderVariantCollection.ShaderVariant-keywords.md) | Array of shader keywords to use in this variant. |
| [passType](ShaderVariantCollection.ShaderVariant-passType.md) | Pass type to use in this variant. |
| [shader](ShaderVariantCollection.ShaderVariant-shader.md) | Shader to use in this variant. |

### Constructors

| Constructor | Description |
| --- | --- |
| [ShaderVariantCollection.ShaderVariant](ShaderVariantCollection.ShaderVariant-ctor.md) | Creates a ShaderVariant structure. |
