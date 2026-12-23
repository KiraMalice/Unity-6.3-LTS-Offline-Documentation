---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.GlobalKeyword.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.GlobalKeyword.html"
source_sha256: 4391cd69b1348a26286eca20afd045de1dbec10bc9bec57943a9fc74a9271929
---

# GlobalKeyword

struct in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents a global shader keyword.

Shader keywords determine which shader variants Unity uses. You can use a `GlobalKeyword` to enable, disable, or check the state of a **global** shader keyword. For information on working with [local shader keywords](Rendering.LocalKeyword.md) and global shader keywords and how they interact, see [Using shader keywords with C# scripts](../Manual/shader-keywords-scripts.md).  
  
To set the state of a global shader keyword, use [Shader.SetKeyword](Shader.SetKeyword.md), [Shader.EnableKeyword](Shader.EnableKeyword.md), or [Shader.DisableKeyword](Shader.DisableKeyword.md). To get all the global shader keywords that exist, use [Shader.globalKeywords](Shader-globalKeywords.md). To get all the global shader keywords that are enabled, use [Shader.enabledGlobalKeywords](Shader-enabledGlobalKeywords.md).  
  
In addition to this, you can also enable or disable a local or global keyword with a `CommandBuffer`. To do this, use [CommandBuffer.SetKeyword](Rendering.CommandBuffer.SetKeyword.md), [CommandBuffer.EnableKeyword](Rendering.CommandBuffer.EnableKeyword.md), or [CommandBuffer.DisableKeyword](Rendering.CommandBuffer.DisableKeyword.md).  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [LocalKeyword](Rendering.LocalKeyword.md).

### Properties

| Property | Description |
| --- | --- |
| [name](Rendering.GlobalKeyword-name.md) | The name of the shader keyword. (Read Only) |

### Constructors

| Constructor | Description |
| --- | --- |
| [GlobalKeyword](Rendering.GlobalKeyword-ctor.md) | Creates and returns a GlobalKeyword struct that represents an existing global shader keyword. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Rendering.GlobalKeyword.Create.md) | Creates and returns a GlobalKeyword that represents a new or existing global shader keyword. |
