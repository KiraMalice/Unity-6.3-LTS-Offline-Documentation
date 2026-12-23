---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticEditorFlags.OffMeshLinkGeneration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticEditorFlags.OffMeshLinkGeneration.html"
source_sha256: c613404288710d011dd165f5bb785392594d5f3cf3ee8d3bc5f92bb875d94be4
---

**Method group is Obsolete**

# [StaticEditorFlags](StaticEditorFlags.md).OffMeshLinkGeneration

## Declaration

```csharp
Obsolete
```

### Description

Attempt to generate an Off-Mesh Link that starts from this GameObject when precomputing navigation data.

For more information, see the documentation on [[wiki:nav-BuildingOffMeshLinksAutomatically|automatically building Off-Mesh Links].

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
        var flags = StaticEditorFlags.OffMeshLinkGeneration;
        GameObjectUtility.SetStaticEditorFlags(go, flags);
    }
}
```

Additional resources: [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md)
