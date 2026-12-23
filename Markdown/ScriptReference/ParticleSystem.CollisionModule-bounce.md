---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CollisionModule-bounce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CollisionModule-bounce.html"
source_sha256: 25c454d3c7f7da75bddf0499cdfba241e4331d0d529d01f08cae10764793893a
---

# [ParticleSystem.CollisionModule](ParticleSystem.CollisionModule.md).bounce

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystem.MinMaxCurve bounce;
```

### Description

How much force is applied to each particle after a collision.

Additional resources: [ParticleSystem.collision](ParticleSystem-collision.md), [MinMaxCurve](ParticleSystem.MinMaxCurve.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 1.0F;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var collision = ps.collision;
        collision.enabled = true;
        collision.type = ParticleSystemCollisionType.World;
        collision.mode = ParticleSystemCollisionMode.Collision3D;

        var collider = GameObject.CreatePrimitive(PrimitiveType.Sphere);
        collider.transform.parent = ps.transform;
        collider.transform.localPosition = new Vector3(0.0f, 0.0f, 13.0f);
        collider.transform.localScale = new Vector3(20.0f, 20.0f, 20.0f);
    }

    void Update()
    {
        var collision = ps.collision;
        collision.bounce = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 40, 100, 30), hSliderValue, 0.0F, 2.0F);
    }
}
```
