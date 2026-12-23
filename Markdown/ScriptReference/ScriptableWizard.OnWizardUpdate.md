---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableWizard.OnWizardUpdate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableWizard.OnWizardUpdate.html"
source_sha256: a6cb048bd007ebea9b97cd6ef7fe4802aca57650fb4d0f5c35daa256a8619a3b
---

# [ScriptableWizard](ScriptableWizard.md).OnWizardUpdate()

## Declaration

```csharp

```

### Description

This is called when the wizard is opened or whenever the user changes something in the wizard.

This allows you to set the [helpString](ScriptableWizard-helpString.md), [errorString](ScriptableWizard-errorString.md) and enable/disable the Create button via [isValid](ScriptableWizard-isValid.md).
Also it lets you change labels (for timers i.e.) or buttons when the wizard is being shown  
  
Additional resources: [ScriptableWizard.DisplayWizard](ScriptableWizard.DisplayWizard.md)  
  
![](../../StaticFiles/ScriptRefImages/CloneObjects.png)  
*ScriptableWizard window for cloning a Game Object.*

```csharp
// Simple Wizard that clones an object several times.

using UnityEngine;
using UnityEditor;
using System.Collections;

public class CloneObjects : ScriptableWizard
{
    public GameObject objectToCopy = null;
    public int numberOfCopies = 2;
    [MenuItem("Example/Clone objects")]
    static void CreateWindow()
    {
        // Creates the wizard for display
        ScriptableWizard.DisplayWizard("Clone an object.", typeof(CloneObjects), "Clone!");
    }

    void OnWizardUpdate()
    {
        helpString = "Clones an object a number of times and move the cloned objects to the origin";
        if (!objectToCopy)
        {
            errorString = "Please assign an object";
            isValid = false;
        }
        else
        {
            errorString = "";
            isValid = true;
        }
    }

    void OnWizardCreate()
    {
        for (int i = 0; i < numberOfCopies; i++)
            Instantiate(objectToCopy, Vector3.zero, Quaternion.identity);
    }
}
```
