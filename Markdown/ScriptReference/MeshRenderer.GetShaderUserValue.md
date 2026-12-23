---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshRenderer.GetShaderUserValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshRenderer.GetShaderUserValue.html"
source_sha256: 773acf2551f3407cdbada08ab5a36cd24ff276c28f3d6530f9e9c4a39e8a09c2
---

# [MeshRenderer](MeshRenderer.md).GetShaderUserValue

[Switch to Manual](../Manual/class-MeshRenderer.md "Go to MeshRenderer Component in the Manual")

## Declaration

```csharp
public uint GetShaderUserValue();
```

### Returns

**uint**
The integer assigned to the renderer as a custom value.

### Description

Returns the custom value assigned to this renderer.

The `GetShaderUserValue` method returns the custom integer assigned to a renderer.  
  
**Note**: By default, the renderer’s value is 0 unless explicitly assigned.  
  
Additional resources: [MeshRenderer.SetShaderUserValue](MeshRenderer.SetShaderUserValue.md).
