---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-sortingGridNormalizedSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-sortingGridNormalizedSize.html"
source_sha256: e2b7d549eb77da99b7c94d42987b145eae3dd7abfd2841eca3af0316bba7431b
---

**Method group is Obsolete**

# [Canvas](Canvas.md).sortingGridNormalizedSize

## Declaration

```csharp
Obsolete 

public int sortingGridNormalizedSize;
```

### Description

The normalized grid size that the canvas will split the renderable area into.

During rendering, the canvas splits the renderable area (bounds of all UI elements) into a grid. This is the normalized size of that grid. For example if you have a renderable area of 100 units with a sortingGridNormalizedSize of 0.1f then each grid cell would be 10 units.  
  
Note: a value of 0 will default to 0.1f.
