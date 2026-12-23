---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticEditorFlags.OccludeeStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticEditorFlags.OccludeeStatic.html"
source_sha256: b86fe005049889108445852225cf6386723ba996f38e7095020ba886675c16db
---

# [StaticEditorFlags](StaticEditorFlags.md).OccludeeStatic

## Declaration

```csharp

```

### Description

Mark the GameObject as a Static Occludee in the occlusion culling system.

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
        var flags = StaticEditorFlags.OccludeeStatic;
        GameObjectUtility.SetStaticEditorFlags(go, flags);
    }
}
```

Additional resources: [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md)
