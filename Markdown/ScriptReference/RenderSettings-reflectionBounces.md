---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderSettings-reflectionBounces.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderSettings-reflectionBounces.html"
source_sha256: 66ee40249cc538c380299e8aa64053aa760ec1112459bbd8ec5140b441fded11
---

# [RenderSettings](RenderSettings.md).reflectionBounces

## Declaration

```csharp
public static int reflectionBounces;
```

### Description

The number of times a reflection includes other reflections.

Defines in how many passes reflections are calculated. In a given pass, the Scene is rendered into a cubemap with the reflections calculated in the previous pass applied to reflective objects.  
  
If set to 1, the Scene will be rendered once, which means that a reflection will not be able to reflect another reflection and reflective objects will show up black, when seen in other reflective surfaces.  
  
If set to 2, the Scene will be rendered twice and reflective objects will show reflections from the first pass, when seen in other reflective surfaces.
