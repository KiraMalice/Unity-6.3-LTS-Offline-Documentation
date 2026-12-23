---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.ShaderVariant-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.ShaderVariant-ctor.html"
source_sha256: e76d5f0d6d924ebfb821af482d69647fbd15a604a3f95836f0a4989b9a7ba245
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# GraphicsStateCollection.ShaderVariant Constructor

## Declaration

```csharp
public GraphicsStateCollection.ShaderVariant(Shader shader,
Rendering.PassIdentifier passId,
LocalKeyword[] keywords);
```

## Declaration

```csharp
public GraphicsStateCollection.ShaderVariant(Material material,
Rendering.PassIdentifier passId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Shader used in the variant. |
| passId | PassIdentifier used in the variant. |
| keywords | Array of keywords used in the variant. |
| material | Material with the shader and enabled keywords used in the variant. |

### Description

Create a ShaderVariant with the provided shader pass and keywords.
