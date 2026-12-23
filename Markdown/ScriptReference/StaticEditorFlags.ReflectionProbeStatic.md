---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticEditorFlags.ReflectionProbeStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticEditorFlags.ReflectionProbeStatic.html"
source_sha256: eb29aa140b35f7802ba6458ff1992e1a402b533391d23202fc4d00b6f5a817dc
---

# [StaticEditorFlags](StaticEditorFlags.md).ReflectionProbeStatic

## Declaration

```csharp

```

### Description

Include this GameObject when when precomputing data for **Reflection Probes** whose **Type** property is set to **Baked**.

For more information, see the documentation on [[wiki:ReflectionProbes|Reflection Probes].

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
        var flags = StaticEditorFlags.ReflectionProbeStatic;
        GameObjectUtility.SetStaticEditorFlags(go, flags);
    }
}
```

Additional resources: [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md)
