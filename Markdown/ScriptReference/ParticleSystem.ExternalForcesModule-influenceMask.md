---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule-influenceMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule-influenceMask.html"
source_sha256: 0ed6e1a4155d053c3e6f0c23e8b948c3309ed5bd4477446d0e6e49affd744f0a
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).influenceMask

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public LayerMask influenceMask;
```

### Description

Particle System Force Field Components with a matching Layer affect this Particle System.

Additional resources: [LayerMask](LayerMask.md).

```csharp
using UnityEngine;

[RequireComponent(typeof(ParticleSystem))]
public class ExampleClass : MonoBehaviour
{
    private ParticleSystem ps;
    public bool layerToggle;
    private readonly int layer0 = 0;
    private readonly int layer1 = 1;

    void Start()
    {
        ps = GetComponent<ParticleSystem>();

        var main = ps.main;
        main.startColor = Color.red;

        var shape = ps.shape;
        shape.enabled = false;

        var externalForces = ps.externalForces;
        externalForces.enabled = true;

        var forceField1 = new GameObject("Force Field 1", typeof(ParticleSystemForceField)).GetComponent<ParticleSystemForceField>();
        forceField1.transform.parent = ps.transform;
        forceField1.transform.localPosition = new Vector3(-3.0f, 0.0f, 3.0f);
        forceField1.transform.localRotation = Quaternion.Euler(0.0f, 0.0f, 180.0f);
        forceField1.transform.localScale = new Vector3(5.0f, 5.0f, 5.0f);
        forceField1.gameObject.layer = layer0;

        forceField1.gravity = 0.04f;
        forceField1.rotationSpeed = 2.0f;
        forceField1.rotationAttraction = 0.02f;

        var forceField2 = new GameObject("Force Field 2", typeof(ParticleSystemForceField)).GetComponent<ParticleSystemForceField>();
        forceField2.transform.parent = ps.transform;
        forceField2.transform.localPosition = new Vector3(3.0f, 0.0f, 3.0f);
        forceField2.transform.localRotation = Quaternion.identity;
        forceField2.transform.localScale = new Vector3(5.0f, 5.0f, 5.0f);
        forceField2.gameObject.layer = layer1;

        forceField2.gravity = 0.04f;
        forceField2.rotationSpeed = 2.0f;
        forceField2.rotationAttraction = 0.02f;
    }

    void Update()
    {
        var externalForces = ps.externalForces;
        externalForces.influenceMask = layerToggle ? (1 << layer0) : (1 << layer1);
    }

    void OnGUI()
    {
        layerToggle = GUI.Toggle(new Rect(25, 40, 100, 30), layerToggle, "Toggle Layer");
    }
}
```
