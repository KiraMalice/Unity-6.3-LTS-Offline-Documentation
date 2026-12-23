---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.CodeEditor.Unregister.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.CodeEditor.Unregister.html"
source_sha256: 50404daafcefbe20f86aab491e3a88b0b8c611df9e46e8dff3a4987c3db906d8
---

# [CodeEditor](Unity.CodeEditor.CodeEditor.md).Unregister

## Declaration

```csharp
public static void Unregister(Unity.CodeEditor.IExternalCodeEditor externalCodeEditor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| externalCodeEditor | The instance of [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md) to remove. |

### Description

Remove an instance of [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md) from the list of registered code editors. Calls ref::Initialize if you select the instance.
