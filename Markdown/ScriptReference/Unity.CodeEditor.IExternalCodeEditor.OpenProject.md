---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.IExternalCodeEditor.OpenProject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.IExternalCodeEditor.OpenProject.html"
source_sha256: 21364c10c9d39bc1f64afbea6620555aae71bb3d7db50c0c9f031fc4765a087e
---

# [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md).OpenProject

## Declaration

```csharp
public bool OpenProject(string filePath,
int line,
int column);
```

### Parameters

| Parameter | Description |
| --- | --- |
| line | Line number to open the file on. |
| column | Column to move cursor to on the specific line. |

### Returns

**bool**
Whether the request went successfully.

### Description

The external code editor needs to handle the request to open a file.

The interface defines a default argument for this method, filePath empty string, line -1, column -1. This requests is a special case where the IDE is requested to open the project, but no specific file, and can be handled differently across integrations.
