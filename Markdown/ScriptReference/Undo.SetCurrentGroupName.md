---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.SetCurrentGroupName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.SetCurrentGroupName.html"
source_sha256: 9c069b0890702cee74326caa4a270ae637fdde97899dbfdab039eb982d2626cf
---

# [Undo](Undo.md).SetCurrentGroupName

## Declaration

```csharp
public static void SetCurrentGroupName(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | New name of the current undo group. |

### Description

Set the name of the current undo group.

Setting a name manually will override an implicitly generated name for the group.  
  
Additional resources: [Undo.GetCurrentGroupName](Undo.GetCurrentGroupName.md).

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
