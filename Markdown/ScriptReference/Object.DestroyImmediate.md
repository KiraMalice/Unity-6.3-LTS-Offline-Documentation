---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Object.DestroyImmediate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Object.DestroyImmediate.html"
source_sha256: e618020f3fb0064f23fab8a178a750be19ef2f624356cd5f63c74e8c7e83a5c7
---

# [Object](Object.md).DestroyImmediate

[Switch to Manual](../Manual/class-Object.md "Go to Object Component in the Manual")

## Declaration

```csharp
public static void DestroyImmediate(Object obj,
bool allowDestroyingAssets = false);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | Object to be destroyed. |
| allowDestroyingAssets | Set to true to allow assets to be destroyed. |

### Description

Destroys the specified object immediately. Use with caution and in Edit mode only.

`DestroyImmediate` is intended for use in scripts that run in Edit mode, not at runtime. In Edit mode, the usual delayed destruction performed by `Destroy` does not occur, so immediate destruction is necessary.  
  
In runtime code, use [Object.Destroy](Object.Destroy.md) instead. This call marks the object for destruction at the end of the current frame, which is safer and prevents many common issues. If you only want to deactivate a GameObject, use [GameObject.SetActive](GameObject.SetActive.md) instead.  
  
Attempting to call `DestroyImmediate` during physics trigger/contact events, animation event callbacks, rendering callbacks, or [MonoBehaviour.OnValidate](MonoBehaviour.OnValidate.md) results in an error.  
  
Using `DestroyImmediate` with the optional `allowDestroyingAssets` parameter set to `true` can permanently remove assets from your project.   
  
Destroying or removing objects from a collection (such as an array or list) while looping through it can cause skipped elements, out-of-bounds errors, or other unpredictable behavior. This is a general programming risk, not unique to Unity.

```csharp
// Select one or more GameObjects in your hierarchy.
// Go to the menu: Tools > Destroy Selected GameObjects Immediately.
// The selected GameObjects will be deleted from the scene immediately.

using UnityEngine;
using UnityEditor;

public class DestroyImmediateExample
{
    [MenuItem("Tools/Destroy Selected GameObjects Immediately")]
    static void DestroySelectedGameObjects()
    {
        // Get all selected GameObjects in the scene
        var selected = Selection.gameObjects;

        if (selected.Length == 0)
        {
            Debug.LogWarning("No GameObjects selected!");
            return;
        }

        foreach (var go in selected)
        {
            // Destroys the object immediately in the editor
            Object.DestroyImmediate(go);
        }
        Debug.Log($"{selected.Length} GameObjects destroyed immediately.");
    }
}
```
