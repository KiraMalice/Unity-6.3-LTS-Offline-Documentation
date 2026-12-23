---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.IExternalCodeEditor.Installations.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.IExternalCodeEditor.Installations.html"
source_sha256: 8c32734d870994dc82722c97cec804e55d1c2d8535d3c5bfa2a8d5a78364a86b
---

# [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md).Installations

## Declaration

```csharp
public Installation[] Installations;
```

### Description

Provide the editor with a list of known and supported editors that this instance supports.

This gets called multiple times through execution and is not expected to be persistent. For example, after calling [TryGetInstallationForPath](Unity.CodeEditor.IExternalCodeEditor.TryGetInstallationForPath.md) this class may realize that you have added a custom code editor.
