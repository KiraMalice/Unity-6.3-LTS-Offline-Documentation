---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableWizard.OnWizardCreate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableWizard.OnWizardCreate.html"
source_sha256: dc39fb2f39627578a200f64f92ab42d534e55257a6520e2522a749cd3dbb30c5
---

# [ScriptableWizard](ScriptableWizard.md).OnWizardCreate()

## Declaration

```csharp

```

### Description

This is called when the user clicks on the Create button.

Here you perform any final creation/modification actions. After OnCreateWizard is called, the wizard is automatically closed.  
  
Additional resources: [ScriptableWizard.DisplayWizard](ScriptableWizard.DisplayWizard.md)  
  
![](../../StaticFiles/ScriptRefImages/ScriptableWizardOnWizardCreate.png)  
*ScriptableWizard window for selecting GameObjects of a certain "type".*

```csharp
// Editor Script that lets you "Select" all the GameObjects that have a certain Component.

using UnityEngine;
using UnityEditor;
using System.Collections;

public class ScriptableWizardOnWizardCreate : ScriptableWizard
{
    [MenuItem("Example/OnWizardCreate example")]
    public static void SelectAllOfTypeMenuIem()
    {
        ScriptableWizard.DisplayWizard(
            "Select objects of type ...",
            typeof(ScriptableWizardOnWizardCreate),
            "Select");
    }

    void OnWizardCreate()
    {
        Object[] objs = FindObjectsOfType(typeof(GameObject));
        ArrayList selectionBuilder = new ArrayList();
        foreach (GameObject go in objs)
        {
            if (go.GetComponent<Camera>())
                selectionBuilder.Add(go);
        }
        Selection.objects = selectionBuilder.ToArray(typeof(GameObject)) as GameObject[];
    }
}
```
