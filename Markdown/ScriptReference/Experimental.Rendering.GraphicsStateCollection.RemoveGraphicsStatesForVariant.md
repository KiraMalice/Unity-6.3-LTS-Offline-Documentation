---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.RemoveGraphicsStatesForVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.RemoveGraphicsStatesForVariant.html"
source_sha256: 469a0e443edd7c2fdb371c4cf78cd9d2620b8000a689454b096f7b1e3eb3b440
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).RemoveGraphicsStatesForVariant

## Declaration

```csharp
public bool RemoveGraphicsStatesForVariant(Shader shader,
Rendering.PassIdentifier passId,
LocalKeyword[] keywords);
```

## Declaration

```csharp
public bool RemoveGraphicsStatesForVariant(Experimental.Rendering.GraphicsStateCollection.ShaderVariant variant);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Shader used in the variant. |
| passId | PassIdentifier used in the variant. |
| keywords | [LocalKeyword](Rendering.LocalKeyword.md) array of keywords used in the variant. |
| variant | The input shader variant. |

### Returns

**bool**
True if successfully removed, false otherwise.

### Description

Remove all associated graphics states from an input shader variant.

Additional resources: [RemoveVariant](Experimental.Rendering.GraphicsStateCollection.RemoveVariant.md), [GetGraphicsStatesForVariant](Experimental.Rendering.GraphicsStateCollection.GetGraphicsStatesForVariant.md).
