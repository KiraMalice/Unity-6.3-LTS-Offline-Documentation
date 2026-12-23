---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.CodeEditor.CodeEditor.Register.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.CodeEditor.CodeEditor.Register.html"
source_sha256: 3c03e4eac9cfa0a44b24ecce9e2c219ca87d7e8883ff381142a85af0c7ad11df
---

# [CodeEditor](Unity.CodeEditor.CodeEditor.md).Register

## Declaration

```csharp
public static void Register(Unity.CodeEditor.IExternalCodeEditor externalCodeEditor);
```

### Parameters

| Parameter | Description |
| --- | --- |
| externalCodeEditor | The instance of [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md) to register and use to communicate with script Assets. |

### Description

Register an instance of [IExternalCodeEditor](Unity.CodeEditor.IExternalCodeEditor.md) to use when populating Preferences/External Tools menu. Calls ref::Initialize if you select the instance.
