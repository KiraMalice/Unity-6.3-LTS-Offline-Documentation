---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.AddVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.AddVariant.html"
source_sha256: 16043a1078de512cff8be4596e9c6859f98c27978d497842279942c92851bc45
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).AddVariant

## Declaration

```csharp
public bool AddVariant(Shader shader,
Rendering.PassIdentifier passId,
LocalKeyword[] keywords);
```

## Declaration

```csharp
public bool AddVariant(Material mat,
Rendering.PassIdentifier passId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Shader used in the variant. |
| passId | PassIdentifier used in the variant. |
| keywords | [LocalKeyword](Rendering.LocalKeyword.md) array of keywords used in the variant. |
| material | Material with the shader and enabled keywords used in the variant. |

### Returns

**bool**
True if a new variant was added, false otherwise.

### Description

Adds a new shader variant to the collection.

If only the `material` is provided, then the generated [ShaderVariant](Experimental.Rendering.GraphicsStateCollection.ShaderVariant.md) will use the set of [Material.enabledKeywords](Material-enabledKeywords.md) combined with the global shader keywords that are **currently enabled** in the active context.
Additional resources: [AddVariants](Experimental.Rendering.GraphicsStateCollection.AddVariants.md), [RemoveVariant](Experimental.Rendering.GraphicsStateCollection.RemoveVariant.md), [ContainsVariant](Experimental.Rendering.GraphicsStateCollection.ContainsVariant.md).
