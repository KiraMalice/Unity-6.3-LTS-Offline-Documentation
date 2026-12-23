---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MenuCommand.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MenuCommand.html"
source_sha256: 7c41f8737988ab6b9d199301ac55bdb29d07686ccdb87f09744204e949c94da7
---

# MenuCommand

class in
UnityEditor

## Declaration

```csharp

```

### Description

Used to extract the context for a [MenuItem](MenuItem.md).

[MenuCommand](MenuCommand.md) objects are passed to custom menu item functions
defined using the [MenuItem](MenuItem.md) attribute.  
  
**Note:** The menu is added to the object and is accessible by right-clicking in the inspector.
The script code requires the CONTEXT option.

```csharp
// Add context menu named "Do Something" to context menu
using UnityEngine;
using UnityEditor;

public class Something : EditorWindow
{
    // Add menu item
    [MenuItem("CONTEXT/Rigidbody/Do Something")]
    static void DoSomething(MenuCommand command)
    {
        Rigidbody body = (Rigidbody)command.context;
        body.mass = 5;
        Debug.Log("Changed Rigidbody's Mass to " + body.mass + " from Context Menu...");
    }
}
```

Additional resources: [MenuItem](MenuItem.md).

### Properties

| Property | Description |
| --- | --- |
| [context](MenuCommand-context.md) | Context is the object that is the target of a menu command. |
| [userData](MenuCommand-userData.md) | An integer for passing custom information to a menu item. |

### Constructors

| Constructor | Description |
| --- | --- |
| [MenuCommand](MenuCommand-ctor.md) | Creates a new MenuCommand object. |
