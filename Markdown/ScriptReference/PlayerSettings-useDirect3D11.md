---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-useDirect3D11.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-useDirect3D11.html"
source_sha256: 361aefb6c6a7b79169635e93b0d7555349740e26dca5b8c9442f659bb4422617
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).useDirect3D11

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static bool useDirect3D11;
```

### Description

Should Direct3D 11 be used when available?

Using DX11 enables more modern graphics features, like [Compute Shaders](../Manual/class-ComputeShader.md),
tessellation shaders and other shader model 4.0-5.0 features.  
  
This flag is specific to Windows Editor, Standalone and Web Player builds.  
  
When set to `true`, Unity will try to use the Direct3D 11 graphics API (which works on Windows Vista
or later OS, and DX10+ level GPU). If that is not available (e.g. DX9 level GPU or Windows XP),
Direct3D 9 will be used instead.  
  
When set to `false`, Direct3D 9 API will be used.
