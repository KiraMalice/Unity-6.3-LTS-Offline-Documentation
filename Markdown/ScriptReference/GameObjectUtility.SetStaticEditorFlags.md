---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObjectUtility.SetStaticEditorFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObjectUtility.SetStaticEditorFlags.html"
source_sha256: 853ecc3c0d2af0144c8d76e6c77b452e44e498cbe01cf21e42ce3e84e14b6860
---

# [GameObjectUtility](GameObjectUtility.md).SetStaticEditorFlags

## Declaration

```csharp
public static void SetStaticEditorFlags(GameObject go,
StaticEditorFlags flags);
```

### Parameters

| Parameter | Description |
| --- | --- |
| go | The GameObject whose Static Editor Flags you want to set. |
| flags | The StaticEditorFlags to set on the GameObject. |

### Description

Sets the StaticEditorFlags of the specified GameObject.

[StaticEditorFlags](StaticEditorFlags.md) determine which Unity systems consider a GameObject as static, and include the GameObject in their precomputations in the Unity Editor. Setting StaticEditorFlags at runtime has no effect on these systems.  
  
For more information, see the  [Unity Manual documentation on Static Editor Flags](../Manual/StaticObjects.md).  
  
The code in this example enables the **Occludee Static** and **Occluder Static** StaticEditorFlags for a GameObject:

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
        var flags = StaticEditorFlags.OccluderStatic | StaticEditorFlags.OccludeeStatic;
        GameObjectUtility.SetStaticEditorFlags(go, flags);
    }
}
```

Additional resources: [StaticEditorFlags](StaticEditorFlags.md), [GameObject.isStatic](GameObject-isStatic.md)
