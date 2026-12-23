---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.ChangeCheckScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.ChangeCheckScope.html"
source_sha256: 664bda729f5f9824ba24eb8f5640365c4256525f7545fd2093f5b6c8ab5d2077
---

# ChangeCheckScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Check if any control was changed inside a block of code.

When needing to check if [GUI.changed](GUI-changed.md) is set to true inside a block of code,
wrap the code inside a ChangeCheckScope like this:

```csharp
using UnityEditor;

class ExampleClass
{
    void ExampleMethod()
    {
        using (var check = new EditorGUI.ChangeCheckScope())
        {
            // Block of code with controls
            // that may set GUI.changed to true

            if (check.changed)
            {
                // Code to execute if GUI.changed
                // was set to true inside the block of code above.
            }
        }
    }
}
```

Additional resources: [EditorGUI.BeginChangeCheck](EditorGUI.BeginChangeCheck.md).

### Properties

| Property | Description |
| --- | --- |
| [changed](EditorGUI.ChangeCheckScope-changed.md) | True if GUI.changed was set to true, otherwise false. |

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUI.ChangeCheckScope](EditorGUI.ChangeCheckScope-ctor.md) | Begins a ChangeCheckScope. |
