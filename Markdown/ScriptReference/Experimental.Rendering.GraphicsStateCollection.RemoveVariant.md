---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.RemoveVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.RemoveVariant.html"
source_sha256: ac3e71bf682b2509db77139356da80b22669a6c7f59325f37ff7f570758f3fa8
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).RemoveVariant

## Declaration

```csharp
public bool RemoveVariant(Shader shader,
Rendering.PassIdentifier passId,
LocalKeyword[] keywords);
```

## Declaration

```csharp
public bool RemoveVariant(Material mat,
Rendering.PassIdentifier passId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Shader used in the variant. |
| passId | PassIdentifier used in the variant. |
| keywords | Array of keywords used in the variant. |
| material | Material with the shader and enabled keywords used in the variant. |

### Returns

**bool**
True if successfully removed, false otherwise.

### Description

Remove [ShaderVariant](Experimental.Rendering.GraphicsStateCollection.ShaderVariant.md) and associated graphics states from collection.

If only the `material` is provided, then this function will only remove a shader variant matching exactly the set of [Material.enabledKeywords](Material-enabledKeywords.md) combined with the global shader keywords that are **currently enabled** in the active context.
Additional resources: [RemoveGraphicsStatesForVariant](Experimental.Rendering.GraphicsStateCollection.RemoveGraphicsStatesForVariant.md), [ContainsVariant](Experimental.Rendering.GraphicsStateCollection.ContainsVariant.md).
