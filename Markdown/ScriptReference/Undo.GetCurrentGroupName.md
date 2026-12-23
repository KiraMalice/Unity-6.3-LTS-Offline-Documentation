---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Undo.GetCurrentGroupName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Undo.GetCurrentGroupName.html"
source_sha256: 2f0d681a4089f26db4912ff7fa0704375e0c4b7aa546875ff1dc806af466d594
---

# [Undo](Undo.md).GetCurrentGroupName

## Declaration

```csharp
public static string GetCurrentGroupName();
```

### Returns

**string**
Name of the current group or an empty string if the current group is empty.

### Description

Get the name that will be shown in the UI for the current undo group.

By default, this name is inferred from the actions in the group. To set the name manually, use [Undo.SetCurrentGroupName](Undo.SetCurrentGroupName.md).
