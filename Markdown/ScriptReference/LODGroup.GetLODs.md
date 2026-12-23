---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LODGroup.GetLODs.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LODGroup.GetLODs.html"
source_sha256: c2df1d47c51c16c9cb49c7919a2a5a39dbfe1a20b14eeb06935c753366f5194a
---

# [LODGroup](LODGroup.md).GetLODs

[Switch to Manual](../Manual/class-LODGroup.md "Go to LODGroup Component in the Manual")

## Declaration

```csharp
public LOD[] GetLODs();
```

### Returns

**LOD[]**
The LOD array.

### Description

Returns the array of LODs.

```csharp
#if UNITY_EDITOR
using UnityEditor;
#endif
using UnityEngine;

[ExecuteInEditMode]
public class DisplayLods : MonoBehaviour
{
#if UNITY_EDITOR
    void OnGUI()
    {
        // Display on the Game view top level information of each LOD for the selected LODGroup.
        if (gameObject != Selection.activeGameObject)
            return;

        var lodGroup = GetComponent<LODGroup>();

        if (lodGroup && gameObject == Selection.activeGameObject)
        {
            LOD[] lods = lodGroup.GetLODs();

            GUILayout.BeginVertical(gameObject.name);
            for (int i=0 ; i<lods.Length ; i++)
            {
                LOD lod = lods[i];

                GUILayout.Label($"LOD {i} : Renderer count = {lod.renderers.Length}, Fade trans. width = {lod.fadeTransitionWidth}, Screen rel. trans. height = {lod.screenRelativeTransitionHeight}");
            }
            GUILayout.EndVertical();
        }
    }
#endif
}
```

Additional resources: [LOD](LOD.md), [SetLODs](LODGroup.SetLODs.md)
