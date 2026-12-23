---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableWizard-isValid.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableWizard-isValid.html"
source_sha256: ffe973d2b9581da0ec48bc1f7c96a12559eac2d44a5be8ff84cf8a5b16ad9ecd
---

# [ScriptableWizard](ScriptableWizard.md).isValid

## Declaration

```csharp
public bool isValid;
```

### Description

Allows you to enable and disable the wizard create button, so that the user can not click it.

Additional resources: [ScriptableWizard.OnWizardUpdate](ScriptableWizard.OnWizardUpdate.md)  
  
![](../../StaticFiles/ScriptRefImages/isValidScriptableWizard.png)  
*The finish button gets disabled until the user sets the number to 5.*

```csharp
// Asks the user to set the var "Number" to 5, if is not set to 5
// the "Finish" button will not be reachable

using UnityEngine;
using UnityEditor;

public class isValidScriptableWizard : ScriptableWizard
{
    public int number = 0;
    [MenuItem("Example/Show isValid Usage")]
    static void CreateWindow()
    {
        ScriptableWizard.DisplayWizard(
            "isValid boolean example",
            typeof(isValidScriptableWizard),
            "Finish");
    }

    void OnWizardUpdate()
    {
        helpString = "Set The number to 5 and press finish";
        if (number != 5)
        {
            errorString = "The number has to be set to 5!";
            isValid = false;
        }
        else
        {
            errorString = "";
            isValid = true;
        }
    }
}
```
