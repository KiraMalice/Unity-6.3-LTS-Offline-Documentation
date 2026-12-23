---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule.GetInfluence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule.GetInfluence.html"
source_sha256: 17c039a52ec352a2fcdf59419178c0fb5a9feb2ca43639700028ac1d08c0dde4
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).GetInfluence

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public ParticleSystemForceField GetInfluence(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index to return the chosen Force Field from. |

### Returns

**ParticleSystemForceField**
The ForceField from the list.

### Description

Gets the [ParticleSystemForceField](ParticleSystemForceField.md) at the given index in the influencers list.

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
