---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbes.TetrahedralizeAsync.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbes.TetrahedralizeAsync.html"
source_sha256: adafc3e85040d70b81ef820b63b4d3be4e23639073c624dc99d9d2076e4d1f5f
---

# [LightProbes](LightProbes.md).TetrahedralizeAsync

## Declaration

```csharp
public static void TetrahedralizeAsync();
```

### Description

Asynchronously tetrahedralize all currently loaded LightProbe positions.

Call this function to asynchronously calculate a Delaunay tetrahedralization of all currently loaded LightProbe positions, and update the [LightProbes](LightProbes.md) object with the result. Note that Unity does not raise an event when this asynchronous method completes.  
  
Call this method after you load a Scene with [LoadSceneMode.Additive](SceneManagement.LoadSceneMode.Additive.md), or unload a Scene with [SceneManager.UnloadSceneAsync](SceneManagement.SceneManager.UnloadSceneAsync.md). Note that updating the tetrahedral tessellation is CPU-intensive. For more information, see [Light Probes and Scene loading](../Manual/light-probes-and-scene-loading.md).

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class TetrahedralizeAsyncExample : MonoBehaviour
{
    void Start()
    {
        // Additively load a Scene containing light probes
        SceneManager.LoadScene("ExampleScene", LoadSceneMode.Additive);

        // Force Unity to asynchronously regenerate the tetrahedral tesselation for all loaded Scenes
        LightProbes.TetrahedralizeAsync();
    }
}
```

Additional resources: [LightProbes.Tetrahedralize](LightProbes.Tetrahedralize.md), [Light Probes in the Unity Manual](../Manual/LightProbes.md), [Lightmapping.Tetrahedralize](Lightmapping.Tetrahedralize.md).
