---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TerrainLayer-normalScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TerrainLayer-normalScale.html"
source_sha256: be7b3bd28dfcfca2fc1a38182d885058d5b43f4b867ff095e213941203d5ad1a
---

# [TerrainLayer](TerrainLayer.md).normalScale

[Switch to Manual](../Manual/class-TerrainLayer.md "Go to TerrainLayer Component in the Manual")

## Declaration

```csharp
public float normalScale;
```

### Description

A float value that scales the normal vector. The minimum value is 0, the maximum value is 1.

Specifying a value of 0 neutrializes the normal vector ((0,0,1) in the tangent space). Specifying a value greater than 1 exaggerates the normal further from the neutral position.
