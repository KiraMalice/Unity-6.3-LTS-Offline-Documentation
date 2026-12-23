---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.GetCurrentGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.GetCurrentGroup.html"
source_sha256: c22a568e9591fb7c6d8e5ec0918df878de38bb04e7011b5cf133f710dc8efc98
---

# [Undo](Undo.md).GetCurrentGroup

## Declaration

```csharp
public static int GetCurrentGroup();
```

### Returns

**int**
The index of the current undo group.

### Description

Unity automatically groups undo operations by the current group index.

The current group index is automatically increased on mouse down, clicking on menu items and other operations.  
  
Additional resources: [Undo.RevertAllDownToGroup](Undo.RevertAllDownToGroup.md), [Undo.CollapseUndoOperations](Undo.CollapseUndoOperations.md).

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
