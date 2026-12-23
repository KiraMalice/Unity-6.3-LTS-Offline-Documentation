---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule.RemoveInfluence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule.RemoveInfluence.html"
source_sha256: 3422eef3b3e828e57be23e7187ae0165adbd68da76d87a721ab8f9dada7d92d1
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).RemoveInfluence

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void RemoveInfluence(int index);
```

## Declaration

```csharp
public void RemoveInfluence(ParticleSystemForceField field);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The index to remove the chosen Force Field from. |
| field | The Force Field to remove from the list. |

### Description

Removes the Force Field from the influencers list at the given index.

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

            GUILayout.BeginHorizontal();
            GUILayout.Label(i + ": " + influence.name);
            if (GUILayout.Button("Remove"))
            {
                externalForcesModule.RemoveInfluence(i);
                --i;
            }
            GUILayout.EndHorizontal();
        }
    }
}
```
