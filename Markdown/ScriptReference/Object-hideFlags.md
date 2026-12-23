---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object-hideFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object-hideFlags.html"
source_sha256: 1856c119c2689f29a97f267b73d0fd88fdf0953e92b40bd9501a968909dbcd58
---

# [Object](Object.md).hideFlags

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public HideFlags hideFlags;
```

### Description

Controls whether the object is hidden, saved with the scene, and editable by the user.

Additional resources: [HideFlags](HideFlags.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Creates a material that is explicitly created & destroyed by the component.
    // Resources.UnloadUnusedAssets will not unload it, and it will not be editable by the inspector.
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
