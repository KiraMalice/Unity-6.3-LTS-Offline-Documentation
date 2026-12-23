---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LightProbes.Tetrahedralize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LightProbes.Tetrahedralize.html"
source_sha256: cbfa62b1c233bb06cf4ea8ab01b581334211f1c16607cad1897eea0e00985295
---

# [LightProbes](LightProbes.md).Tetrahedralize

## Declaration

```csharp
public static void Tetrahedralize();
```

### Description

Synchronously tetrahedralize the currently loaded LightProbe positions.

Call this function to tetrahedralize the currently loaded LightProbe positions.
You should generally only call this function upon receiving a [LightProbes.needsRetetrahedralization](LightProbes-needsRetetrahedralization.md) event.

```csharp
using UnityEngine;
using UnityEngine.SceneManagement;

public class TetrahedralizeExample : MonoBehaviour
{
    void Start()
    {
        // Additively load a Scene containing light probes
        SceneManager.LoadScene("ExampleScene", LoadSceneMode.Additive);

        // Force Unity to synchronously regenerate the tetrahedral tesselation for all loaded Scenes
        LightProbes.Tetrahedralize();
    }
}
```

Additional resources: [LightProbes.TetrahedralizeAsync](LightProbes.TetrahedralizeAsync.md), [Light Probes in the Unity Manual](../Manual/LightProbes.md), [Lightmapping.Tetrahedralize](Lightmapping.Tetrahedralize.md).
