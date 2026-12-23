---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule.RemoveAllInfluences.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule.RemoveAllInfluences.html"
source_sha256: 138fa4497d014b2cec571e21f787dc82e8f0bc9bfdd7635bd3571c138f47da5d
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).RemoveAllInfluences

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void RemoveAllInfluences();
```

### Description

Removes every Force Field from the influencers list.

When [influenceFilter](ParticleSystem.ExternalForcesModule-influenceFilter.md) is set to [ParticleSystemGameObjectFilter.List](ParticleSystemGameObjectFilter.List.md) then only Force Fields in the influencers list affect the Particle System.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    ParticleSystem.ExternalForcesModule externalForcesModule;

    void Start()
    {
        // Create a default particle system
        var particleSystemGameObject = new GameObject("Particle System");
        var system = particleSystemGameObject.AddComponent<ParticleSystem>();

        // Create a force field to influence the particle system
        var forceFieldGameObject = new GameObject("Force Field");
        var forceField = forceFieldGameObject.AddComponent<ParticleSystemForceField>();
        forceField.endRange = 5;
        forceFieldGameObject.transform.position = new Vector3(0, 0, 10);

        // Add the force to the particle systems external forces influencers.
        externalForcesModule = system.externalForces;
        externalForcesModule.enabled = true;
        externalForcesModule.influenceFilter = ParticleSystemGameObjectFilter.List;
        externalForcesModule.AddInfluence(forceField);
    }

    void OnGUI()
    {
        if (GUILayout.Button("Remove All"))
        {
            externalForcesModule.RemoveAllInfluences();
        }
    }
}
```
