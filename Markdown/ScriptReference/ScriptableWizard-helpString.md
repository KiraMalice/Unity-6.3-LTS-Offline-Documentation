---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableWizard-helpString.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableWizard-helpString.html"
source_sha256: 1cc09e86df2d611342e97a68d17eaf620abebc077e6cb4df13f2066c5d41deae
---

# [ScriptableWizard](ScriptableWizard.md).helpString

## Declaration

```csharp
public string helpString;
```

### Description

Allows you to set the help text of the wizard.

Additional resources: [ScriptableWizard.OnWizardUpdate](ScriptableWizard.OnWizardUpdate.md)  
  
![](../../StaticFiles/ScriptRefImages/HelpString.png)  
*Help string on a ScriptableWizard window.*

```csharp
// Creates a simple Wizard window and prints the HelpString
// in the Wizard window.

using UnityEngine;
using UnityEditor;

public class HelpString : ScriptableWizard
{
    [MenuItem("Example/Show Help String")]
    static void CreateWindow()
    {
        ScriptableWizard.DisplayWizard("", typeof(HelpString), "Finish");
    }

    void OnWizardUpdate()
    {
        helpString = "This string describes what the Scriptable Wizard does.";
    }
}
```
