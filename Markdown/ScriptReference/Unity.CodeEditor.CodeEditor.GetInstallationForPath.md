---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.CodeEditor.GetInstallationForPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.CodeEditor.GetInstallationForPath.html"
source_sha256: 63b9afd1cb0e33e1589e9917652cdf4051b14f92d253f35c68d63d301729f1c7
---

# [CodeEditor](Unity.CodeEditor.CodeEditor.md).GetInstallationForPath

## Declaration

```csharp
public Unity.CodeEditor.CodeEditor.Installation GetInstallationForPath(string editorPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| editorPath | The absolute path to an executable. |

### Returns

**Installation**
An [Installation](Unity.CodeEditor.CodeEditor.Installation.md) representation of the path.

### Description

Each registered code editor package has an instance of [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md). This method invokes [IExternalCodeEditor.TryGetInstallationForPath](Unity.CodeEditor.IExternalCodeEditor.TryGetInstallationForPath.md) on that instance. It finds the first instance that returns a valid installation, and returns the installation.
