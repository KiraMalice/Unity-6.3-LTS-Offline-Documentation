---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-materialTemplate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-materialTemplate.html"
source_sha256: 267f436660c1578c708d7c964b3cc87e18d8102d6e21026dbf3ef3d89705216a
---

# [Terrain](Terrain.md).materialTemplate

## Declaration

```csharp
public Material materialTemplate;
```

### Description

The custom material Unity uses to render the Terrain.

You can use this property to give the Terrain a custom material to render with.   
  
Unity doesn't make a copy of the custom material internally, so modifying `materialTemplate` will affect all Terrain objects that use the same material.
