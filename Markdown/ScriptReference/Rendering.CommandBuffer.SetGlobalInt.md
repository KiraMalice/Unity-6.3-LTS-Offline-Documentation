---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.CommandBuffer.SetGlobalInt.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.CommandBuffer.SetGlobalInt.html"
source_sha256: 6e4617cc8e250fd6fbad6037ce60715c1048157056f9bc9e9ccb06e9d1067729
---

# [CommandBuffer](Rendering.CommandBuffer.md).SetGlobalInt

## Declaration

```csharp
public void SetGlobalInt(string name,
int value);
```

## Declaration

```csharp
public void SetGlobalInt(int nameID,
int value);
```

### Description

Adds a command to set the value of a given property for all Shaders, where the property has a type of `Int` in ShaderLab code.

When Unity executes the CommandBuffer, it sets the value of the given property for all Shaders. Internally, the shader property types `Float` and `Int` are treated exactly the same; therefore, this function is an alias to [SetGlobalFloat](Rendering.CommandBuffer.SetGlobalFloat.md).  
  
For properties that use the ShaderLab type `Integer`, which are internally represented as integers, use [SetGlobalInteger](Rendering.CommandBuffer.SetGlobalInteger.md).
