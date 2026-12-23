---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material-passCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material-passCount.html"
source_sha256: 24b431d2fc5138cba0828b3fce2b23ae41ba58cd9c09d0c89e90f7f425d5a247
---

# [Material](Material.md).passCount

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public int passCount;
```

### Description

How many passes are in this material (Read Only).

This returns the number of passes made such as in direct drawing code.
For example, drawing 3D primitives with [GL.Begin](GL.Begin.md), [GL.End](GL.End.md), and also drawing meshes using [Graphics.DrawMeshNow](Graphics.DrawMeshNow.md).  
  
Additional resources: [SetPass](Material.SetPass.md) function, [GL](GL.md) class, [ShaderLab documentation](../Manual/Shaders.md).
