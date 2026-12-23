---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection-transforms.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection-transforms.html"
source_sha256: bc3974eb3e35b077e0e765a4210b08059baa8a294021d1a4a39c741d58661dc1
---

# [Selection](Selection.md).transforms

## Declaration

```csharp
public static Transform[] transforms;
```

### Description

Returns the top level selection, excluding Prefabs.

This is the most common selection type when working with Scene objects.

```csharp
using UnityEngine;
using UnityEditor;

class LookAtMainCamera : ScriptableObject
{
    [MenuItem("Example/Selection looks at Main Camera _l")]

    static void Look()
    {
        var camera = Camera.main;

        if (camera)
        {
            foreach (Transform transform in Selection.transforms)
            {
                Undo.RegisterUndo(transform, transform.name + " Looks at Main Camera");
                transform.LookAt(camera.transform);
            }
        }
    }

    //The menu item will be disabled if nothing is selected.
    [MenuItem("Example/Selection looks at Main Camera _l", true)]
    static bool ValidateSelection()
    {
        return Selection.transforms.Length != 0;
    }
}
```
