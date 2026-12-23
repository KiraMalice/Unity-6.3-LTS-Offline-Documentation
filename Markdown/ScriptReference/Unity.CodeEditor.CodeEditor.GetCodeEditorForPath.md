---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.CodeEditor.GetCodeEditorForPath.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.CodeEditor.GetCodeEditorForPath.html"
source_sha256: 596b96b0ecc8aa3e461f447be54e606e84e64446503ef8480210b0974532d7ef
---

# [CodeEditor](Unity.CodeEditor.CodeEditor.md).GetCodeEditorForPath

## Declaration

```csharp
public Unity.CodeEditor.IExternalCodeEditor GetCodeEditorForPath(string editorPath);
```

### Parameters

| Parameter | Description |
| --- | --- |
| editorPath | The absolute path to an executable. |

### Returns

**IExternalCodeEditor**
Returns an [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md) representing the package responsible for the editor path.

### Description

Each registered code editor package has an instance of [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md). This method invokes [IExternalCodeEditor.TryGetInstallationForPath](Unity.CodeEditor.IExternalCodeEditor.TryGetInstallationForPath.md) on that instance. It returns the first instance that returns a valid installation.
