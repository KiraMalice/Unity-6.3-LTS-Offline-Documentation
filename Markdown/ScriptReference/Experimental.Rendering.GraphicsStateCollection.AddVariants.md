---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.AddVariants.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.AddVariants.html"
source_sha256: 3fbb0f86843002eff4ca50979ef779eabe2491d807f1ff33d55ba1ca7fb14f00
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).AddVariants

## Declaration

```csharp
public bool AddVariants(Material mat,
int subshaderIndex = -1);
```

### Parameters

| Parameter | Description |
| --- | --- |
| material | Material with the shader and enabled keywords used in the variant. |
| subshaderIndex | The index of the subshader within the shader used in the variant. |

### Returns

**bool**
True if at least one new variant was added, false otherwise.

### Description

Adds one or more new shader variants to the collection.

If `subshaderIndex` is not specified, then one [ShaderVariant](Experimental.Rendering.GraphicsStateCollection.ShaderVariant.md) will attempt to be added for each shader pass in every SubShader of the `material` parameter's [Shader](Shader.md).
Otherwise, at most [Shader.GetPassCountInSubshader](Shader.GetPassCountInSubshader.md) number of variants will be added using the specified `subshaderIndex`.  
  
 All generated shader variants will use the set of [Material.enabledKeywords](Material-enabledKeywords.md) combined with the global shader keywords that are **currently enabled** in the active context.
Additional resources: [AddVariant](Experimental.Rendering.GraphicsStateCollection.AddVariant.md), [RemoveVariant](Experimental.Rendering.GraphicsStateCollection.RemoveVariant.md), [ContainsVariant](Experimental.Rendering.GraphicsStateCollection.ContainsVariant.md).
