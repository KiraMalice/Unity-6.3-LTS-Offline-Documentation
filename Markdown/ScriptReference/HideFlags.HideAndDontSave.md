---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HideFlags.HideAndDontSave.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HideFlags.HideAndDontSave.html"
source_sha256: a09edf05b1fbf1f9deb168a713470cdebab97fe906c9737a42330eef9606dbe8
---

# [HideFlags](HideFlags.md).HideAndDontSave

## Declaration

```csharp

```

### Description

The GameObject is not shown in the Hierarchy, not saved to the Scene, and not unloaded by [Resources.UnloadUnusedAssets](Resources.UnloadUnusedAssets.md).

This is most commonly used for GameObjects which are created by a script and are purely under the script's control.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Creates a Material that is explicitly created & destroyed by the component.
    // Resources.UnloadUnusedAssets will not unload it, and it will not be editable by the Inspector.
    private Material ownedMaterial;
    void OnEnable()
    {
        ownedMaterial = new Material(Shader.Find("Diffuse"));
        ownedMaterial.hideFlags = HideFlags.HideAndDontSave;
        GetComponent<Renderer>().sharedMaterial = ownedMaterial;
    }

    // Objects created as hide and don't save must be explicitly destroyed by the owner of the object.
    void OnDisable()
    {
        DestroyImmediate(ownedMaterial);
    }
}
```
