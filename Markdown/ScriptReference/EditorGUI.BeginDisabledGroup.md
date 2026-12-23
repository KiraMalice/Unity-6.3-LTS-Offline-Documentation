---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.BeginDisabledGroup.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.BeginDisabledGroup.html"
source_sha256: 83670babba5274376445f155732a8ece91778e4615fb115b4bddcd6b16d2fdc2
---

# [EditorGUI](EditorGUI.md).BeginDisabledGroup

## Declaration

```csharp
public static void BeginDisabledGroup(bool disabled);
```

### Parameters

| Parameter | Description |
| --- | --- |
| disabled | Boolean specifying if the controls inside the group should be disabled. |

### Description

Create a group of controls that can be disabled.

If disabled is true, the controls inside the group will be disabled.
If false, the enabled/disabled state will not be changed.  
  
Note: The use of [DisabledScope](EditorGUI.DisabledScope.md) is usually preferred over EditorGUI.BeginDisabledGroup()/EditorGUI.EndDisabledGroup(), as it provides a safer, scoped mechanism. Please refer to the [DisabledScope](EditorGUI.DisabledScope.md) documentation for more information.

```csharp
using UnityEditor;

class ExampleClass
{
    bool canJump = false;
    float jumpHeight = 0f;

    void Example()
    {
        canJump = EditorGUILayout.Toggle("Can Jump", canJump);

        // Disable the jumping height control if canJump is false:
        EditorGUI.BeginDisabledGroup(canJump == false);
        jumpHeight = EditorGUILayout.FloatField("Jump Height", jumpHeight);
        EditorGUI.EndDisabledGroup();
    }
}
```

The group cannot be used to enable controls that would otherwise be disabled to begin with.
The groups can be nested and the controls within a child group will be disabled
both if that child group is itself disabled or if a parent group is.
