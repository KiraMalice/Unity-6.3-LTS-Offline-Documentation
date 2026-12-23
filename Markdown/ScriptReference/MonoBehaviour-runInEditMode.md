---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoBehaviour-runInEditMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoBehaviour-runInEditMode.html"
source_sha256: 15752fc8e9c4e1431748ddc530bf802e801e227607ef68cd819c74f951b20436
---

# [MonoBehaviour](MonoBehaviour.md).runInEditMode

[Switch to Manual](../Manual/class-MonoBehaviour.md "Go to MonoBehaviour Component in the Manual")

## Declaration

```csharp
public bool runInEditMode;
```

### Description

Allow a specific instance of a MonoBehaviour to run in edit mode (only available in the editor).

By default, script components are only executed in play mode.
By setting this property, the MonoBehaviour will have its callback functions executed while the Editor is not in playmode.  
  
See Also: [ExecuteInEditMode](ExecuteInEditMode.md).
