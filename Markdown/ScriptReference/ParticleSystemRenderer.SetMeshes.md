---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer.SetMeshes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer.SetMeshes.html"
source_sha256: 865cb40663263670c68ea1fe9f98c19314ecc52b77112a58608c4efebac507ee
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).SetMeshes

## Declaration

```csharp
public void SetMeshes(Mesh[] meshes);
```

## Declaration

```csharp
public void SetMeshes(Mesh[] meshes,
int size);
```

### Parameters

| Parameter | Description |
| --- | --- |
| meshes | The array of Meshes to use. |
| size | The number of elements from the Mesh array to apply. |

### Description

Sets the Meshes that the [ParticleSystemRenderer](ParticleSystemRenderer.md) uses to display particles when the [ParticleSystemRenderer.renderMode](ParticleSystemRenderer-renderMode.md) is set to [ParticleSystemRenderMode.Mesh](ParticleSystemRenderMode.Mesh.md).

Additional resources: [ParticleSystemRenderer.renderMode](ParticleSystemRenderer-renderMode.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    private ParticleSystemRenderer psr;

    void Start() {

        ps = GetComponent<ParticleSystem>();
        psr = GetComponent<ParticleSystemRenderer>();

        psr.renderMode = ParticleSystemRenderMode.Mesh;
        psr.SetMeshes(new Mesh[]{ Resources.GetBuiltinResource<Mesh>("Capsule.fbx"), Resources.GetBuiltinResource<Mesh>("Cube.fbx"), Resources.GetBuiltinResource<Mesh>("Sphere.fbx") });
    }

    void OnGUI() {
        GUI.Label(new Rect(25, 40, 200, 30), "Mesh Count: " + psr.meshCount.ToString());
    }
}
```
