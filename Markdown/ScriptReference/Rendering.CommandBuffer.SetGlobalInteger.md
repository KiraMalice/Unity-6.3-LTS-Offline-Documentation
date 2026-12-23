---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalInteger.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalInteger.html"
source_sha256: 922c567e64a910138027552c106357d215dc849d8a22e217698389f8ae29255d
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalInteger

## Declaration

```csharp
public void SetGlobalInteger(int nameID,
int value);
```

## Declaration

```csharp
public void SetGlobalInteger(string name,
int value);
```

### Description

Adds a command to set the value of a given property for all Shaders, where the property is an integer.

When Unity executes the CommandBuffer, it sets the value of the given property for all Shaders. The effect is as the same as calling [Shader.SetGlobalInteger](Shader.SetGlobalInteger.md).  
  
For properties that use the legacy ShaderLab type `Int`, which are internally represented as floats, use [SetGlobalInt](Rendering.CommandBuffer.SetGlobalInt.md).
