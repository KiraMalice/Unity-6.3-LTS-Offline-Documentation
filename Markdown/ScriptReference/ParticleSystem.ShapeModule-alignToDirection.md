---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ShapeModule-alignToDirection.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ShapeModule-alignToDirection.html"
source_sha256: c43635262de8e077e10244d6b77b559728711e9674d039029f3ca37e12987f8b
---

# [ParticleSystem.ShapeModule](ParticleSystem.ShapeModule.md).alignToDirection

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public bool alignToDirection;
```

### Description

Align particles based on their initial direction of travel.

The Shape Module supports setting the initial rotation of particles based on their direction of travel. This can be useful to make particles appear to have originated from the surface of a Mesh (for example, paint flaking off a surface). This works with any shape type. Unity applies any ParticleSystem.startRotation on top of this setting, so you can use both together.  
  
You can use this setting in conjunction with the [ParticleSystem.MainModule.startRotation](ParticleSystem.MainModule-startRotation.md) setting; Unity adds the rotation given by [ParticleSystem.MainModule.startRotation](ParticleSystem.MainModule-startRotation.md) on top of the value that [ParticleSystem.ShapeModule.alignToDirection](ParticleSystem.ShapeModule-alignToDirection.md) calculates.  
  
For example: add a [ParticleSystem.MainModule.startRotation](ParticleSystem.MainModule-startRotation.md) of 90 degrees when using [ParticleSystem.ShapeModule.alignToDirection](ParticleSystem.ShapeModule-alignToDirection.md), and all the particles become perpendicular to the surface, like little spikes sticking out of it.

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool toggle = true;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        var shape = ps.shape;
        shape.alignToDirection = toggle;
    }

    void OnGUI()
    {
        toggle = GUI.Toggle(new Rect(25, 45, 200, 30), toggle, "Align To Direction");
    }
}
```
