---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SkinnedMeshRenderer.GetShaderUserValue.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SkinnedMeshRenderer.GetShaderUserValue.html"
source_sha256: 90b7ed20c949219127ee3dd25952fea5ec7ad294dc226c9fe0c43d46a57891fe
---

# [SkinnedMeshRenderer](SkinnedMeshRenderer.md).GetShaderUserValue

[Switch to Manual](../Manual/class-SkinnedMeshRenderer.md "Go to SkinnedMeshRenderer Component in the Manual")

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
  
Additional resources: [SkinnedMeshRenderer.SetShaderUserValue](SkinnedMeshRenderer.SetShaderUserValue.md).
