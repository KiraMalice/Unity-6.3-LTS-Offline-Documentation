---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Canvas-normalizedSortingGridSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Canvas-normalizedSortingGridSize.html"
source_sha256: 36f4db5676486adc24772e89342a9577e00f5b440277458c7289b42486438ba2
---

# [Canvas](Canvas.md).normalizedSortingGridSize

## Declaration

```csharp
public float normalizedSortingGridSize;
```

### Description

The normalized grid size that the canvas will split the renderable area into.

During rendering, the canvas splits the renderable area (bounds of all UI elements) into a grid. This is the normalized size of that grid. For example if you have a renderable area of 100 units with a sortingGridNormalizedSize of 0.1f then each grid cell would be 10 units.  
  
Note: a value of 0 will default to 0.1f.
