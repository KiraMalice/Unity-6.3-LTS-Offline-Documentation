---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ProjectWindowCallback.EndNameEditAction.Action.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ProjectWindowCallback.EndNameEditAction.Action.html"
source_sha256: e14ca89a09a25d4325dbf9a8b57a7c6a109e7522dac8fa3cc4d29ebe13101175
---

# [EndNameEditAction](ProjectWindowCallback.EndNameEditAction.md).Action

## Declaration

```csharp
public void Action(int instanceId,
string pathName,
string resourceFile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceId | The instance ID of the edited asset. |
| pathName | The path to the asset. |
| resourceFile | The resource file string argument passed to ProjectWindowUtil.StartNameEditingIfProjectWindowExists. |

### Description

Unity calls this function when the user accepts an edited name, either by pressing the Enter key or by losing the keyboard input focus.
