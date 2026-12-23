---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DisabledGroupScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DisabledGroupScope.html"
source_sha256: 1af3251d51cd825921a56f6f4a5c8c6553e87bf5ea3bd1d6aee3c5a063bfbd5e
---

# DisabledGroupScope

class in
UnityEditor

## Declaration

```csharp

```

### Description

Create a group of controls that can be disabled.

If disabled is true, the controls inside the group will be disabled.
If false, the enabled/disabled state will not be changed.  
  
The group cannot be used to enable controls that would otherwise be disabled to begin with.
The groups can be nested and the controls within a child group will be disabled
both if that child group is itself disabled or if a parent group is.  
  
Note: For memory efficiency, the use of struct [DisabledScope](EditorGUI.DisabledScope.md) is preferred over class EditorGUI.DisabledGroupScope. Please refer to the [DisabledScope](EditorGUI.DisabledScope.md) documentation for more information.

```csharp
using UnityEngine;
using UnityEditor;

public class ExampleClass : MonoBehaviour
{
    bool canJump = false;
    float jumpHeight = 0f;

    void Example()
    {
        canJump = EditorGUILayout.Toggle("Can Jump", canJump);

        // Disable the jumping height control if canJump is false:
        using (new EditorGUI.DisabledGroupScope(canJump == false))
        {
            jumpHeight = EditorGUILayout.FloatField("Jump Height", jumpHeight);
        }
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUI.DisabledGroupScope](EditorGUI.DisabledGroupScope-ctor.md) | Create a new DisabledGroupScope and begin the corresponding group. |
