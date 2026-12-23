---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/StaticEditorFlags.BatchingStatic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/StaticEditorFlags.BatchingStatic.html"
source_sha256: e919d1b9c2fb05593b25b08b726bba38a3e6150e7fd3b6f278695414cabe8523
---

# [StaticEditorFlags](StaticEditorFlags.md).BatchingStatic

## Declaration

```csharp

```

### Description

Combine the GameObject's Mesh with other eligible Meshes, to potentially reduce runtime rendering costs.

For more information, see the documentation on [Static Batching](../Manual/DrawCallBatching.md).  
  
Note that you can use [StaticBatchingUtility.Combine](StaticBatchingUtility.Combine.md) to combine Meshes that do not have this StaticEditorFlag enabled at runtime.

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
        var flags = StaticEditorFlags.BatchingStatic;
        GameObjectUtility.SetStaticEditorFlags(go, flags);
    }
}
```

Additional resources: [GameObjectUtility.SetStaticEditorFlags](GameObjectUtility.SetStaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md), [StaticBatchingUtility.Combine](StaticBatchingUtility.Combine.md)
