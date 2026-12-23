---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GetGraphicsStateCountForVariant.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GetGraphicsStateCountForVariant.html"
source_sha256: ab78e0dd8df0e50986e5604d2f248d93af3fc6fbe0dc890d0791bb10f84099eb
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).GetGraphicsStateCountForVariant

## Declaration

```csharp
public int GetGraphicsStateCountForVariant(Shader shader,
Rendering.PassIdentifier passId,
LocalKeyword[] keywords);
```

## Declaration

```csharp
public int GetGraphicsStateCountForVariant(Experimental.Rendering.GraphicsStateCollection.ShaderVariant variant);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | Shader used in the variant. |
| passId | PassIdentifier used in the variant. |
| keywords | [LocalKeyword](Rendering.LocalKeyword.md) array of keywords used in the variant. |
| variant | The input shader variant. |

### Returns

**int**
The number of graphics states associated to input shader variant.

### Description

Get the number of graphics states associated with an input shader variant.

Additional resources: [totalGraphicsStateCount](Experimental.Rendering.GraphicsStateCollection-totalGraphicsStateCount.md), [GetGraphicsStatesForVariant](Experimental.Rendering.GraphicsStateCollection.GetGraphicsStatesForVariant.md).
