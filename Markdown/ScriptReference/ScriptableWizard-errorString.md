---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableWizard-errorString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableWizard-errorString.html"
source_sha256: 19cb31dfef174c36a04f09f6a2cf9d3b7957883d3fd06be6fd35c923d506ce0e
---

# [ScriptableWizard](ScriptableWizard.md).errorString

## Declaration

```csharp
public string errorString;
```

### Description

Allows you to set the error text of the wizard.

Additional resources: [ScriptableWizard.OnWizardUpdate](ScriptableWizard.OnWizardUpdate.md)  
  
![](../../StaticFiles/ScriptRefImages/ErrorString.png)  
*Error String on a ScriptableWizard window.*

```csharp
// Creates a simple Wizard window and prints an error
// string until you set the number to 5

using UnityEngine;
using UnityEditor;

public class ErrorString : ScriptableWizard
{
    public int number = 0;
    [MenuItem("Example/Show Error String")]
    static void CreateWindow()
    {
        ScriptableWizard.DisplayWizard("Error String example", typeof(ErrorString), "Close");
    }

    void OnWizardUpdate()
    {
        helpString = "Set The number to 5";
        if (number != 5)
            errorString = "The number has to be set to 5!";
        else
            errorString = "";
    }
}
```
