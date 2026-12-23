---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.MainModule-startSize3D.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.MainModule-startSize3D.html"
source_sha256: 850435c9e899287b17d1bdd3fa49841252ec26b5037b93915ef590574a8f9035
---

# [ParticleSystem.MainModule](ParticleSystem.MainModule.md).startSize3D

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool startSize3D;
```

### Description

A flag to enable specifying particle size individually for each axis.

Additional resources: [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValueX = 1.0F;
    public float hSliderValueY = 1.0F;
    public float hSliderValueZ = 1.0F;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startSize3D = true;

        var psr = GetComponent<ParticleSystemRenderer>();
        psr.renderMode = ParticleSystemRenderMode.Mesh;
        psr.mesh = Resources.GetBuiltinResource<Mesh>("Cube.fbx");// use a mesh, because billboards have no Z axis size
        psr.material = new Material(Shader.Find("Sprites/Default"));
    }

    void Update()
    {
        var main = ps.main;
        main.startSizeXMultiplier = hSliderValueX;
        main.startSizeYMultiplier = hSliderValueY;
        main.startSizeZMultiplier = hSliderValueZ;
    }

    void OnGUI()
    {
        hSliderValueX = GUI.HorizontalSlider(new Rect(25, 45, 100, 30), hSliderValueX, 0.0F, 360.0F * Mathf.Deg2Rad);
        hSliderValueY = GUI.HorizontalSlider(new Rect(25, 75, 100, 30), hSliderValueY, 0.0F, 360.0F * Mathf.Deg2Rad);
        hSliderValueZ = GUI.HorizontalSlider(new Rect(25, 105, 100, 30), hSliderValueZ, 0.0F, 360.0F * Mathf.Deg2Rad);
    }
}
```
