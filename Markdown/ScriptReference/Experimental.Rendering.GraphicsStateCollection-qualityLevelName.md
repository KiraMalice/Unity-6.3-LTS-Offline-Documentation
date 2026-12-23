---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Rendering.GraphicsStateCollection-qualityLevelName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Rendering.GraphicsStateCollection-qualityLevelName.html"
source_sha256: bc90884ada7cad4210ab3ceafa092dacc5998eb91bfc1a76551f67035ebc6553
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [GraphicsStateCollection](Experimental.Rendering.GraphicsStateCollection.md).qualityLevelName

## Declaration

```csharp
public string qualityLevelName;
```

### Description

The quality level the collection is intended to be used with.

Different quality levels will result in a different set of shader variants and graphics states being used.
The active quality level is recorded when tracing a collection.  
  
Additional resources: [QualitySettings.names](QualitySettings-names.md).
