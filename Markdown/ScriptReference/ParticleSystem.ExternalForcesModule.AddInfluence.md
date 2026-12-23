---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule.AddInfluence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule.AddInfluence.html"
source_sha256: 17dd603cf3dccc3caae672e37419e8c31ad2e25191310c1264e0fe326c2de035
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).AddInfluence

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void AddInfluence(ParticleSystemForceField field);
```

### Parameters

| Parameter | Description |
| --- | --- |
| field | The Force Field to add to the influencers list. |

### Description

Adds a [ParticleSystemForceField](ParticleSystemForceField.md) to the influencers list.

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
        GUILayout.Label("Particle System Influencers:");
        for (int i = 0; i < externalForcesModule.influenceCount; ++i)
        {
            var influence = externalForcesModule.GetInfluence(i);
            GUILayout.Label(i + ": " + influence.name);
        }
    }
}
```
