---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HideFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HideFlags.html"
source_sha256: f1c1514af57e3132ee08f2097be7a4239179fa00477804af15e6955c5e5b56c5
---

# HideFlags

enumeration

## Declaration

```csharp

```

### Description

Bit mask that controls object destruction, saving and visibility in inspectors.

Additional resources: [Object.hideFlags](Object-hideFlags.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    // Creates a material that is explicitly created & destroyed by the component.
    // Resources.UnloadUnusedAssets will not unload it, and it will not be editable by the inspector.
    private Material ownedMaterial;
    void OnEnable()
    {
        ownedMaterial = new Material(Shader.Find("Diffuse"));
        ownedMaterial.hideFlags = HideFlags.HideAndDontSave;
        GetComponent<Renderer>().sharedMaterial = ownedMaterial;
    }

    // Objects created as hide and don't save must be explicitly destroyed by the owner of the object.
    void OnDisable()
    {
        DestroyImmediate(ownedMaterial);
    }
}
```

If you set `HideFlags` to `DontSaveInEditor`, `DontSaveInBuild`, or `HideInHierarchy`, the object is removed internally from the Scene and from from its current physics scene. This includes both 2D and 3D physics scenes. The object also triggers its `OnDisable` and `OnEnable` calls.   
  
You can use these flags to control whether instantiated assets, such as ScriptableObjects and Materials, that have not yet been saved to the project using [AssetDatabase](AssetDatabase.md) (that is, they are not persistent) are serialized to the scene or not.

### Properties

| Property | Description |
| --- | --- |
| [None](HideFlags.None.md) | A normal, visible object. This is the default. |
| [HideInHierarchy](HideFlags.HideInHierarchy.md) | The object will not appear in the hierarchy. |
| [HideInInspector](HideFlags.HideInInspector.md) | It is not possible to view it in the inspector. |
| [DontSaveInEditor](HideFlags.DontSaveInEditor.md) | The object will not be saved to the Scene in the editor. |
| [NotEditable](HideFlags.NotEditable.md) | The object is not editable in the Inspector. |
| [DontSaveInBuild](HideFlags.DontSaveInBuild.md) | The object will not be saved when building a player. |
| [DontUnloadUnusedAsset](HideFlags.DontUnloadUnusedAsset.md) | The object will not be unloaded by Resources.UnloadUnusedAssets. |
| [DontSave](HideFlags.DontSave.md) | The object will not be saved to the Scene. It will not be destroyed when a new Scene is loaded. It is a shortcut for HideFlags.DontSaveInBuild | HideFlags.DontSaveInEditor | HideFlags.DontUnloadUnusedAsset. |
| [HideAndDontSave](HideFlags.HideAndDontSave.md) | The GameObject is not shown in the Hierarchy, not saved to the Scene, and not unloaded by Resources.UnloadUnusedAssets. |
