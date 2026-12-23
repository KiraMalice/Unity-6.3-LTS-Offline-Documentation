---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState-forceCullMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection.GraphicsState-forceCullMode.html"
source_sha256: d258becd8de6393cd19c147aa060f5014cce567c11fe52228f6524e67d86b5a5
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection.GraphicsState](Experimental.Rendering.GraphicsStateCollection.GraphicsState.md).forceCullMode

## Declaration

```csharp
public Rendering.CullMode forceCullMode;
```

### Description

The forced cull mode in this rendering configuration.

Setting the [ShadowCastingMode.TwoSided](Rendering.ShadowCastingMode.TwoSided.md) flag or using certain built-in effects can result in the cull mode being explicitly forced.
