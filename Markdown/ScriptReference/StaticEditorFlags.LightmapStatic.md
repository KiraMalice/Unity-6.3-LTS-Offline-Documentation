---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticEditorFlags.LightmapStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticEditorFlags.LightmapStatic.html"
source_sha256: 199b36deca98b3dbe0d971e59b53ada66890e3b1fc929610dbf8fbea653694bf
---

**Method group is Obsolete**

# [StaticEditorFlags](StaticEditorFlags.md).LightmapStatic

## Declaration

```csharp
Obsolete
```

### Description

Include the GameObject when precomputing lighting data.

For more information on precomputed lighting, see the documentation on [the Lighting system](../Manual/LightingOverview.md).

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
        var flags = StaticEditorFlags.LightmapStatic;
        GameObjectUtility.SetStaticEditorFlags(go, flags);
    }
}
```

Additional resources: [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md)
