---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Selection.GetFiltered.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Selection.GetFiltered.html"
source_sha256: c62342da6a664200ab510962eb97fc90b8773d62d130929fd776d76b8e621861
---

# [Selection](Selection.md).GetFiltered

## Declaration

```csharp
public static Object[] GetFiltered(Type type,
SelectionMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| type | Only objects of this type will be retrieved. |
| mode | Further options to refine the selection. |

### Description

Returns the current selection filtered by type and mode.

For a selected GameObject that has multiple Components of `type`, only the first one will be included in the results.   
If `type` is a subclass of [Component](Component.md) or [GameObject](GameObject.md) the full SelectionMode is supported.   
If `type` does not subclass from [Component](Component.md) or [GameObject](GameObject.md) (eg. [Mesh](Mesh.md) or [ScriptableObject](ScriptableObject.md)) only [SelectionMode.ExcludePrefab](SelectionMode.ExcludePrefab.md) and [SelectionMode.Editable](SelectionMode.Editable.md) are supported.

```csharp
using UnityEngine;
using UnityEditor;

class ToggleActive : ScriptableObject
{
    [MenuItem("Example/Toggle Active of Selected %i")]
    static void DoToggle()
    {
        Object[] activeGOs =
            Selection.GetFiltered(
                typeof(GameObject),
                SelectionMode.Editable | SelectionMode.TopLevel);

        foreach (GameObject obj in activeGOs)
        {
            obj.SetActive(!obj.activeSelf);
        }
    }
}
```
