---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticEditorFlags.NavigationStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticEditorFlags.NavigationStatic.html"
source_sha256: 832e0df3d9da55594ff2882e3e0491d21b31360912aea80c04d4bb4781b83568
---

**Method group is Obsolete**

# [StaticEditorFlags](StaticEditorFlags.md).NavigationStatic

## Declaration

```csharp
Obsolete
```

### Description

Include the GameObject when precomputing navigation data.

For more information, see the documentation on [[wiki:nav-NavigationSystem|the Navigation system].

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
        var flags = StaticEditorFlags.NavigationStatic;
        GameObjectUtility.SetStaticEditorFlags(go, flags);
    }
}
```

Additional resources: [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md)
