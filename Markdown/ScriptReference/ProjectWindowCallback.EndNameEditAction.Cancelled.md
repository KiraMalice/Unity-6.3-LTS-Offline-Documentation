---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ProjectWindowCallback.EndNameEditAction.Cancelled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ProjectWindowCallback.EndNameEditAction.Cancelled.html"
source_sha256: b20673bfc5fbd6d72960e9b2a335f38681d92e99479c746ecd76f7dd7a78aee5
---

# [EndNameEditAction](ProjectWindowCallback.EndNameEditAction.md).Cancelled

## Declaration

```csharp
public void Cancelled(int instanceId,
string pathName,
string resourceFile);
```

### Parameters

| Parameter | Description |
| --- | --- |
| instanceId | The instance ID of the asset that the user attempted to edit. |
| pathName | The path to the asset. |
| resourceFile | The resource file string argument passed to ProjectWindowUtil.StartNameEditingIfProjectWindowExists. |

### Description

Unity calls this function when the user presses the Escape key to cancel editing a name.
