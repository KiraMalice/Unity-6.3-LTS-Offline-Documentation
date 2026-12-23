---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.IExternalCodeEditor.TryGetInstallationForPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.IExternalCodeEditor.TryGetInstallationForPath.html"
source_sha256: 69fd07bd98e90b3bc891212fd308bffff523e2a1bf0494b0218bc297a611a0e1
---

# [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md).TryGetInstallationForPath

## Declaration

```csharp
public bool TryGetInstallationForPath(string editorPath,
out Unity.CodeEditor.CodeEditor.Installation installation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| editorPath | The absolute path of the chosen code editor. |
| installation | To store the resulting [Installation](Unity.CodeEditor.CodeEditor.Installation.md). If return value is false, this result is ignored. |

### Returns

**bool**
Whether this [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md) can support the **editorPath** implementation.

### Description

Unity stores the path of the chosen editor. An instance of [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md) can take responsibility for this path, by returning true when this method is being called. The `out` variable **installation** need to be constructed with the path and the name that should be shown in the "External Tools" code editor list.

For supported code editor paths, this function sets the output variable **installation** to an instance of [Installation](Unity.CodeEditor.CodeEditor.Installation.md) which describes the name that appears in the Editor Preference > Editor Tool section.
