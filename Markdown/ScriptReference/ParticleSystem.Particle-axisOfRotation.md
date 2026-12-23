---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.Particle-axisOfRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.Particle-axisOfRotation.html"
source_sha256: 32a56d04c6b0b7ab10330ac8dcf575f9469d56dcd2f325bccd02682171b32d6d
---

# [ParticleSystem.Particle](ParticleSystem.Particle.md).axisOfRotation

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public Vector3 axisOfRotation;
```

### Description

Mesh particles rotate around this axis.

Mesh particles travel around an axis set up for each particle.

```csharp
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    public bool overrideAxisOfRotation;
    private ParticleSystem ps;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();
    }

    void Update()
    {
        if (overrideAxisOfRotation)
        {
            ParticleSystem.Particle[] particles = new ParticleSystem.Particle[ps.particleCount];
            ps.GetParticles(particles);

            for (int i = 0; i < particles.Length; i++)
                particles[i].axisOfRotation = Vector3.up;

            ps.SetParticles(particles, ps.particleCount);
        }
    }

    private void OnGUI()
    {
        bool newValue = GUI.Toggle(new Rect(10, 10, 200, 30), overrideAxisOfRotation, new GUIContent("Override Axis of Rotation"));
        if (newValue != overrideAxisOfRotation)
        {
            ps.Clear();
            overrideAxisOfRotation = newValue;
        }
    }
}
```
