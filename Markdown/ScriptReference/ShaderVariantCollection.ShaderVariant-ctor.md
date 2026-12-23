---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderVariantCollection.ShaderVariant-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderVariantCollection.ShaderVariant-ctor.html"
source_sha256: 71648d1f78cde8eee16d2c33ff224d47cb7704992725959f7986057435997ffb
---

# ShaderVariantCollection.ShaderVariant Constructor

## Declaration

```csharp
public ShaderVariantCollection.ShaderVariant(Shader shader,
Rendering.PassType passType,
params string[] keywords);
```

### Description

Creates a ShaderVariant structure.

Note that this will throw an ArgumentException if shader is null, pass type does not exist or variant with the passed keywords is not found.  
  
Additional resources: [ShaderVariantCollection.Add](ShaderVariantCollection.Add.md).
