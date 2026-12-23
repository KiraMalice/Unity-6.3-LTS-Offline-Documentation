---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContextMenu-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContextMenu-ctor.html"
source_sha256: 7ea4cba2100b60cb2302c101078b533d580a56e0698505a24cdf25778a92ff86
---

# ContextMenu Constructor

## Declaration

```csharp
public ContextMenu(string itemName);
```

## Declaration

```csharp
public ContextMenu(string itemName,
bool isValidateFunction);
```

## Declaration

```csharp
public ContextMenu(string itemName,
bool isValidateFunction,
int priority);
```

### Parameters

| Parameter | Description |
| --- | --- |
| itemName | The name of the context menu item. |
| isValidateFunction | Whether this is a validate function (defaults to false). |
| priority | Priority used to override the ordering of the menu items (defaults to 1000000). The lower the number the earlier in the menu it will appear. |

### Description

Adds the function to the context menu of the component.

In the inspector of the attached script. When the user selects the context menu,
the function will be executed.  
  
This is most useful for automatically setting up Scene data from the script.
The function has to be non-static.

```csharp
using UnityEngine;

public class ContextTesting : MonoBehaviour
{
    /// Add a context menu named "Do Something" in the inspector
    /// of the attached script.
    [ContextMenu("Do Something")]
    void DoSomething()
    {
        Debug.Log("Perform operation");
    }
}
```
