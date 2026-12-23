---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GlobalKeyword-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GlobalKeyword-ctor.html"
source_sha256: b877a64dd6f414d8b57f8482ccd7038c989427d58cc4f896a0b356f444095dee
---

# GlobalKeyword Constructor

## Declaration

```csharp
public GlobalKeyword(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the global shader keyword. |

### Description

Creates and returns a GlobalKeyword struct that represents an existing global shader keyword.

If a global shader keyword with the given name exists in Unity's internal list of global shader keywords, Unity creates and returns a `GlobalKeyword` struct to represent it. Otherwise, Unity still creates a struct, but throws an error.  
  
To add a new global shader keyword to Unity's internal list at the same time as creating a `GlobalKeyword` to represent it, use [GlobalKeyword.Create](Rendering.GlobalKeyword.Create.md) instead.  
  
To get all the global shader keywords that already exist, use [Shader.globalKeywords](Shader-globalKeywords.md).  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md), [GlobalKeyword](Rendering.GlobalKeyword.md), [EnableKeyword](Shader.EnableKeyword.md), [DisableKeyword](Shader.DisableKeyword.md), [SetKeyword](Shader.SetKeyword.md), [IsKeywordEnabled](Shader.IsKeywordEnabled.md), [enabledGlobalKeywords](Shader-enabledGlobalKeywords.md), [globalKeywords](Shader-globalKeywords.md).
