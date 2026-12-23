---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ExternalForcesModule.SetInfluence.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ExternalForcesModule.SetInfluence.html"
source_sha256: b9a2b8dd476dbe2dfa67f3e276254cd69ea5b0dad8d49acea2792ccba1f95292
---

# [ParticleSystem.ExternalForcesModule](ParticleSystem.ExternalForcesModule.md).SetInfluence

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp
public void SetInfluence(int index,
ParticleSystemForceField field);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | Index to assign the Force Field. |
| field | Force Field that to assign. |

### Description

Assigns the Force Field at the given index in the influencers list.

When [influenceFilter](ParticleSystem.ExternalForcesModule-influenceFilter.md) is set to [ParticleSystemGameObjectFilter.List](ParticleSystemGameObjectFilter.List.md) then only Force Fields in the influencers list affect the Particle System.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public ParticleSystem system;
    public ParticleSystemForceField field1;
    public ParticleSystemForceField field2;

    ParticleSystem.ExternalForcesModule m_ExternalForcesModule;

    void Start()
    {
        if (system == null)
        {
            Debug.LogError("Please assign a Particle System to `system`.");
            enabled = false;
            return;
        }

        if (field1 == null || field2 == null)
        {
            Debug.LogError("Please assign a ParticleSystemForceField to `field1` and `field2`.");
            enabled = false;
            return;
        }

        m_ExternalForcesModule = system.externalForces;
        m_ExternalForcesModule.enabled = true;
        m_ExternalForcesModule.influenceFilter = ParticleSystemGameObjectFilter.List;
        m_ExternalForcesModule.AddInfluence(field1);
    }

    void OnGUI()
    {
        Debug.Assert(m_ExternalForcesModule.influenceCount == 1);
        var currentForceField = m_ExternalForcesModule.GetInfluence(0);

        GUILayout.BeginHorizontal();
        GUILayout.Label("Influence: " + currentForceField.name);

        if (GUILayout.Button("Toggle"))
        {
            m_ExternalForcesModule.SetInfluence(0, currentForceField == field1 ? field2 : field1);
        }

        GUILayout.EndHorizontal();
    }
}
```
