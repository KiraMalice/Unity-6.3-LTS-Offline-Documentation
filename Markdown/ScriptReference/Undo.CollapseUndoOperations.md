---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.CollapseUndoOperations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.CollapseUndoOperations.html"
source_sha256: 72a7013486d62844ca3fb1ad5e92c661ae2dc86d2cedd44652bf371da31c1c4f
---

# [Undo](Undo.md).CollapseUndoOperations

## Declaration

```csharp
public static void CollapseUndoOperations(int groupIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| groupIndex | The group index to collapse undo operations to. |

### Description

Collapses all undo operations down to group index together into one step.

The current group index automatically increases on mouse down, by clicking on menu items, and other operations. This method collapses all undo operations with group indices above the provided group index to that group index. This is used by the color picker to combine all color modifications into a single step once the color picker is closed, while they are seperate operations when the color picker is still open.

```csharp
using UnityEditor;
using UnityEngine;

public class ResetPositionForSelectedGameObjectsExample : MonoBehaviour
{
    [MenuItem("MyMenu/Reset Positions of Selected GameObjects")]
    static void ResetPositionForSelectedGameObjects()
    {
        Undo.SetCurrentGroupName("Zero out selected gameObjects");
        int group = Undo.GetCurrentGroup();

        Undo.RecordObjects(Selection.transforms, "transform selected objects");

        foreach (Transform t in Selection.transforms)
        {
            t.position = Vector3.zero;
        }

        Undo.CollapseUndoOperations(group);
    }
}
```
