---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LODGroup.SetLODs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LODGroup.SetLODs.html"
source_sha256: bb28fc5b89712d730affa7ecbc673c59d97a3195d6b4c3f13842acfd2116f115
---

# [LODGroup](LODGroup.md).SetLODs

[Switch to Manual](../Manual/class-LODGroup.md "Go to LODGroup Component in the Manual")

## Declaration

```csharp
public void SetLODs(LOD[] lods);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lods | The LODs to use for this group. |

### Description

Set the LODs for the LOD group. This removes any existing LODs configured on the LODGroup.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public LODGroup group;

    void Start()
    {
        // Programmatically create a LOD group and add LOD levels.
        // Create a GUI that allows for forcing a specific LOD level.
        group = gameObject.AddComponent<LODGroup>();

        // Add 4 LOD levels
        LOD[] lods = new LOD[4];
        for (int i = 0; i < 4; i++)
        {
            PrimitiveType primType = PrimitiveType.Cube;
            switch (i)
            {
                case 1:
                    primType = PrimitiveType.Capsule;
                    break;
                case 2:
                    primType = PrimitiveType.Sphere;
                    break;
                case 3:
                    primType = PrimitiveType.Cylinder;
                    break;
            }
            GameObject go = GameObject.CreatePrimitive(primType);
            go.transform.parent = gameObject.transform;
            Renderer[] renderers = new Renderer[1];
            renderers[0] = go.GetComponent<Renderer>();
            lods[i] = new LOD(1.0F / (i + 2), renderers);
        }
        group.SetLODs(lods);
        group.RecalculateBounds();
    }

    void OnGUI()
    {
        if (GUILayout.Button("Enable / Disable"))
            group.enabled = !group.enabled;

        if (GUILayout.Button("Default"))
            group.ForceLOD(-1);

        if (GUILayout.Button("Force 0"))
            group.ForceLOD(0);

        if (GUILayout.Button("Force 1"))
            group.ForceLOD(1);

        if (GUILayout.Button("Force 2"))
            group.ForceLOD(2);

        if (GUILayout.Button("Force 3"))
            group.ForceLOD(3);

        if (GUILayout.Button("Force 4"))
            group.ForceLOD(4);

        if (GUILayout.Button("Force 5"))
            group.ForceLOD(5);

        if (GUILayout.Button("Force 6"))
            group.ForceLOD(6);
    }
}
```

Additional resources: [LOD](LOD.md), [GetLODs](LODGroup.GetLODs.md)
