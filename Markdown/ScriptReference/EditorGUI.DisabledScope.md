---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DisabledScope.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DisabledScope.html"
source_sha256: e0b3b8215c8a58a89e460cf6f82391e9b896930aac7f0522c7970d2c186748ee
---

# DisabledScope

struct in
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
either if that child group is itself disabled or if a parent group is.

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
        using (new EditorGUI.DisabledScope(canJump == false))
        {
            jumpHeight = EditorGUILayout.FloatField("Jump Height", jumpHeight);
        }
    }
}
```

### Constructors

| Constructor | Description |
| --- | --- |
| [EditorGUI.DisabledScope](EditorGUI.DisabledScope-ctor.md) | Create a new DisabledScope and begin the corresponding group. |
