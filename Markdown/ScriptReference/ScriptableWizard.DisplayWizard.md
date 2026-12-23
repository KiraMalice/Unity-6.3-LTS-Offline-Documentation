---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableWizard.DisplayWizard.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableWizard.DisplayWizard.html"
source_sha256: 67adc0620aafeb6878c9b38a800efb7974f5e00884167963953f60ef7dff6878
---

# [ScriptableWizard](ScriptableWizard.md).DisplayWizard

## Declaration

```csharp
public static T DisplayWizard(string title);
```

### Parameters

| Parameter | Description |
| --- | --- |
| title | The title shown at the top of the wizard window. |

### Returns

**T**
The wizard.

### Description

Creates a wizard.

When the user hits the Create button [OnWizardCreate](ScriptableWizard.OnWizardCreate.md) function will be called.
DisplayWizard will only show one wizard for every wizard class.  
  
![](../../StaticFiles/ScriptRefImages/ScriptableWizardDisplayWizard.png)  
*Simple Wizard window that copies a GameObject several times.*

```csharp
// Simple Wizard that clones an object.

using UnityEngine;
using UnityEditor;
using System.Collections;

public class ScriptableWizardDisplayWizard : ScriptableWizard
{
    public GameObject objectToCopy = null;
    public int numberOfCopies = 2;
    [MenuItem("Example/Show DisplayWizard usage")]
    static void CreateWindow()
    {
        // Creates the wizard for display
        ScriptableWizard.DisplayWizard("Copy an object.",
            typeof(ScriptableWizardDisplayWizard),
            "Copy!");
    }

    void OnWizardUpdate()
    {
        helpString = "Clones an object a number of times";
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

---

## Declaration

```csharp
public static T DisplayWizard(string title,
string createButtonName);
```

## Declaration

```csharp
public static T DisplayWizard(string title,
string createButtonName,
string otherButtonName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| title | The title shown at the top of the wizard window. |
| createButtonName | The text shown on the create button. |
| otherButtonName | The text shown on the optional other button. Leave this parameter out to leave the button out. |

### Returns

**T**
The wizard.

### Description

Creates a wizard.

When the user hits the Create button [OnWizardCreate](ScriptableWizard.OnWizardCreate.md) function will be called.
DisplayWizard will only show one wizard for every wizard class.

---

## Declaration

```csharp
public static ScriptableWizard DisplayWizard(string title,
Type klass,
string createButtonName = "Create",
string otherButtonName = "");
```

### Parameters

| Parameter | Description |
| --- | --- |
| title | The title shown at the top of the wizard window. |
| klass | The class implementing the wizard. It has to derive from [ScriptableWizard](ScriptableWizard.md). |
| createButtonName | The text shown on the create button. |
| otherButtonName | The text shown on the optional other button. Leave this parameter out to leave the button out. |

### Returns

**ScriptableWizard**
The wizard.

### Description

Creates a wizard.

When the user hits the Create button [OnWizardCreate](ScriptableWizard.OnWizardCreate.md) function will be called.
DisplayWizard will only show one wizard for every wizard class.
