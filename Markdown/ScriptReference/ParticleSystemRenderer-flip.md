---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemRenderer-flip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemRenderer-flip.html"
source_sha256: 8606f93001487d02ea1e2c045e7ae8fdb55b940087202ee7908f49c5edc6bd7a
---

# [ParticleSystemRenderer](ParticleSystemRenderer.md).flip

## Declaration

```csharp
public Vector3 flip;
```

### Description

Flip a percentage of the particles, along each axis.

Set between 0 and 1, where higher values cause a higher proportion of the particles to flip, and 1 causes all particles to flip.

```csharp
using UnityEngine;
using UnityEditor;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour {

    private ParticleSystemRenderer psr;
    public Vector3 flip;

    void Start() {

        psr = GetComponent<ParticleSystemRenderer>();

        psr.material = new Material(Shader.Find("Sprites/Default"));  // square material so we can see the pivot more easily
        psr.mesh = Resources.GetBuiltinResource<Mesh>("Capsule.fbx");
    }

    void Update() {

        psr.flip = flip;
    }

    void OnGUI() {

        GUI.Label(new Rect(25, 40, 100, 30), "X");
        GUI.Label(new Rect(25, 80, 100, 30), "Y");
        GUI.Label(new Rect(25, 120, 100, 30), "Z");

        flip.x = GUI.HorizontalSlider(new Rect(65, 25, 100, 30), flip.x, 0.0f, 1.0f);
        flip.y = GUI.HorizontalSlider(new Rect(65, 65, 100, 30), flip.y, 0.0f, 1.0f);
        flip.z = GUI.HorizontalSlider(new Rect(65, 105, 100, 30), flip.z, 0.0f, 1.0f);
    }
}
```
