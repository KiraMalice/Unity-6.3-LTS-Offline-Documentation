---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VersionControl.IPopupMenuExtension.DisplayPopupMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VersionControl.IPopupMenuExtension.DisplayPopupMenu.html"
source_sha256: d24add0be6ad70434fa92c9c33c8aed0c9a8cc5b3eea58504cc0a8e6c90f9821
---

# [IPopupMenuExtension](VersionControl.IPopupMenuExtension.md).DisplayPopupMenu

## Declaration

```csharp
public void DisplayPopupMenu(Rect position);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position of the context menu. |

### Description

Displays a version control system context menu.

The menu is shown when a user right clicks the top left corner of an asset icon.

```csharp
using UnityEditor;
using UnityEditor.VersionControl;
using UnityEngine;

[VersionControl("Custom")]
public class CustomVersionControlObject : VersionControlObject, IPopupMenuExtension
{
    public void DisplayPopupMenu(Rect position)
    {
        EditorUtility.DisplayPopupMenu(position, "CONTEXT/Custom", null);
    }

    [MenuItem("CONTEXT/Custom/Print Selected Assets")]
    static void PrintSelectedAssets()
    {
        var guids = Selection.assetGUIDs;
        if (guids == null || guids.Length == 0)
        {
            Debug.LogWarning("Empty selection.");
            return;
        }

        var message = "Selected asset(s):";
        foreach (var guid in guids)
        {
            var path = AssetDatabase.GUIDToAssetPath(guid);
            message += ' ' + path;
        }
        Debug.Log(message);
    }
}
```

Additional resources: [IPopupMenuExtension](VersionControl.IPopupMenuExtension.md), [VersionControlObject](VersionControl.VersionControlObject.md).
