---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.CodeEditor.GetFoundScriptEditorPaths.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.CodeEditor.GetFoundScriptEditorPaths.html"
source_sha256: 27e42eda7f58b8a9e6cd3c34875478ecd813c5867400833b02c53851121b2d9a
---

# [CodeEditor](Unity.CodeEditor.CodeEditor.md).GetFoundScriptEditorPaths

## Declaration

```csharp
public Dictionary<string,string> GetFoundScriptEditorPaths();
```

### Returns

**Dictionary<string,string>**
A Dictionary that maps names to editor paths.

### Description

Collects all installations from registered instances of [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md). This is done using [IExternalCodeEditor.Installations](Unity.CodeEditor.IExternalCodeEditor.Installations.md).
