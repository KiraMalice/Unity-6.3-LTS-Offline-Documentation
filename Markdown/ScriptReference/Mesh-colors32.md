---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh-colors32.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh-colors32.html"
source_sha256: 282fa2ec4e92575359451a607af55479a0e1bb138f5fae2cd44262c2fe7c7e5c
---

# [Mesh](Mesh.md).colors32

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public Color32[] colors32;
```

### Description

Vertex colors of the Mesh.

Same as [colors](Mesh-colors.md), except using [Color32](Color32.md) structure is better for performance.  
  
**Note:** The [Mesh.colors32](Mesh-colors32.md) array has to be modified or created externally from the Mesh.
See, for example, the note on the [uv](Mesh-uv.md) page.
