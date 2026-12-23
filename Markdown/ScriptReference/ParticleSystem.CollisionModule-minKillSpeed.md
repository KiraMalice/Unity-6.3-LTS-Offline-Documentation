---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.CollisionModule-minKillSpeed.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.CollisionModule-minKillSpeed.html"
source_sha256: 64d7b5c415f2e8a0db13edd50954daaddc9cde863386918433f3ba55c5f5cbad
---

# [ParticleSystem.CollisionModule](ParticleSystem.CollisionModule.md).minKillSpeed

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public float minKillSpeed;
```

### Description

Kill particles whose speed falls below this threshold, after a collision.

Additional resources: [ParticleSystem.collision](ParticleSystem-collision.md).

```csharp
using UnityEngine;
using System.Collections;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public float hSliderValue = 2.0F;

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
        collision.minKillSpeed = hSliderValue;
    }

    void OnGUI()
    {
        hSliderValue = GUI.HorizontalSlider(new Rect(25, 40, 100, 30), hSliderValue, 0.0F, 10.0F);
    }
}
```
