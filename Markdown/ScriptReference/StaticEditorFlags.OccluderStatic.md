---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticEditorFlags.OccluderStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticEditorFlags.OccluderStatic.html"
source_sha256: b68808773b9313d72fdf1edcdb2bcb5f3d181328dae7f7f5c1e5866307b57983
---

# [StaticEditorFlags](StaticEditorFlags.md).OccluderStatic

## Declaration

```csharp

```

### Description

Mark the GameObject as a Static Occluder in the occlusion culling system.

For more information, see the documentation on [the Occlusion Culling system](../Manual/OcclusionCulling.md).

```csharp
using UnityEngine;
using UnityEditor;
public class StaticEditorFlagsExample
{
    [MenuItem("Examples/Create GameObject and set Static Editor Flags")]
    static void CreateGameObjectAndSetStaticEditorFlags()
    {
        // Create a GameObject
        var go = new GameObject("Example");
        // Set the GameObject's StaticEditorFlags
        var flags = StaticEditorFlags.OccluderStatic;
        GameObjectUtility.SetStaticEditorFlags(go, flags);
    }
}
```

Additional resources: [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md)
