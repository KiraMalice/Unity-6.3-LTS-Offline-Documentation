---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.ContainsVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.ContainsVariant.html"
source_sha256: 6b74316b3be81aaabcae51991e6dfe96164dc0ac975435bf5bc59c81166807f8
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).ContainsVariant

## Declaration

```csharp
public bool ContainsVariant(Shader shader,
Rendering.PassIdentifier passId,
LocalKeyword[] keywords);
```

## Declaration

```csharp
public bool ContainsVariant(Material mat,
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
True if variant exists in collection, false otherwise.

### Description

Check if the specified [ShaderVariant](Experimental.Rendering.GraphicsStateCollection.ShaderVariant.md) exists in the collection.

If only the `material` is provided, then this function will check for a shader variant using the set of [Material.enabledKeywords](Material-enabledKeywords.md) combined with the global shader keywords that are **currently enabled** in the active context.
Additional resources: [AddVariant](Experimental.Rendering.GraphicsStateCollection.AddVariant.md), [RemoveVariant](Experimental.Rendering.GraphicsStateCollection.RemoveVariant.md).
