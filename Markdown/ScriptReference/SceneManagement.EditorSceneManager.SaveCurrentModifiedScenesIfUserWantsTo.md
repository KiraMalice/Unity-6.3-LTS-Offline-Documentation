---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneManagement.EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneManagement.EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo.html"
source_sha256: fad0ab3d571f0ae0ed7e9520c306dcad44c44313cd76665dc2454a143c5dc7c7
---

# [EditorSceneManager](SceneManagement.EditorSceneManager.md).SaveCurrentModifiedScenesIfUserWantsTo

## Declaration

```csharp
public static bool SaveCurrentModifiedScenesIfUserWantsTo();
```

### Returns

**bool**
Returns true if the user clicked **Save** or **Don't Save** to indicate that that it is ok to close the open scenes after the dialog closes. Returns false if the user clicked **Cancel** to abort.

### Description

Asks the user if they want to save the current open modified Scene or Scenes in the Hierarchy.

The [SaveCurrentModifiedScenesIfUserWantsTo](SceneManagement.EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo.md)() shows a dialog listing the modified Scenes.  
  
This method is intended to be used when closing scenes. It opens a dialog box asking the user what they want to do, to ensure they don't lose unsaved scene changes that they want to keep.  
  
The dialog box has three options: **Save**, **Don't Save**, and **Cancel**.  
  
If the user selects **Save**, the Editor saves the modified Scenes. If the user selects **Don't Save**, the Editor does nothing.
However, both **Save** and \_Don't Save\_\_ indicate that the user is okay to proceed with the current operation (closing the Scenes). Therefore both these choices return true to indicate that the operation can continue.  
  
If the user selects **Cancel**, it means the user wants to cancel the operation that caused this dialog to appear (i.e. the user does not want to close the Scenes). This option causes the method to return false.

```csharp
// Add an editor menu item that enables Scenes to be saved or not,
// This example adds the editor extension into an Examples menu.

using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;

public class ExampleClass : MonoBehaviour
{
    [MenuItem("Examples/Save current Scene(s) if required")]
    static void MaybeSaveScenes()
    {
        if (EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo())
        {
            Debug.Log("Continue... (Save or Don't Save was clicked)");
        }
        else
        {
            Debug.Log("Abort... (Cancel was clicked)");
        }
    }
}
```
