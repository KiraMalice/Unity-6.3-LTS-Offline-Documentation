---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorPrefs.DeleteAll.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorPrefs.DeleteAll.html"
source_sha256: 169a312cabbc9b5a23bb3bd590e5ae77c8946a49a3443de34fb898be816b3283
---

# [EditorPrefs](EditorPrefs.md).DeleteAll

## Declaration

```csharp
public static void DeleteAll();
```

### Description

Removes all keys and values from the preferences. Use with caution.

![](../../StaticFiles/ScriptRefImages/ClearEditorPrefs.png)
  
*Clears all editor prefs keys.*

```csharp
// Clear all the editor prefs keys.
//
// Warning: this will also remove editor preferences such as the list of recently opened projects, etc.

using UnityEngine;
using UnityEditor;

public class DeleteAllExample : ScriptableObject
{
    [MenuItem("Examples/EditorPrefs/Clear all Editor Preferences")]
    static void deleteAllExample()
    {
        if (EditorUtility.DisplayDialog("Delete all editor preferences.",
            "Are you sure you want to delete all the editor preferences? " +
            "This action cannot be undone.", "Yes", "No"))
        {
            Debug.Log("yes");
            EditorPrefs.DeleteAll();
        }
    }
}
```
