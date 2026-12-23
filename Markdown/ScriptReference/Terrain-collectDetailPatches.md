---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Terrain-collectDetailPatches.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Terrain-collectDetailPatches.html"
source_sha256: c6d8b0e97a1108cf7b6d57d47cee0b74d54e0d2a308ba1d3af2295a40519d8cd
---

# [Terrain](Terrain.md).collectDetailPatches

## Declaration

```csharp
public bool collectDetailPatches;
```

### Description

Collect detail patches from memory.

By default the property value is true, meaning the detail patches in the Terrain will be removed from memory when not visible. If the property is set to false, the patches are kept in memory until the Terrain object is destroyed or the collectDetailPatches property is set to true. By setting the property to false all the detail patches for a given density will be initialized and kept in memory. Changing the density will recreate the patches.  
  
Note that detail patches can use a large amount of memory, therefore this property when set to false can increase the memory usage of your application significantly.  
  
The value is not serialized with Terrain component.  
  
Additional resources: [detailObjectDensity](Terrain-detailObjectDensity.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Start()
    {
        Terrain.activeTerrain.collectDetailPatches = false;
    }
}
```
