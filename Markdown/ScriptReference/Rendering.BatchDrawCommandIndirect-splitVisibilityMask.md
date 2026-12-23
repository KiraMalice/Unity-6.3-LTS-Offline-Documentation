---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandIndirect-splitVisibilityMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandIndirect-splitVisibilityMask.html"
source_sha256: 015c3620e9b58d68909b9122c276333acad6153d53737e7ea9bfbf269de57c05
---

# [BatchDrawCommandIndirect](Rendering.BatchDrawCommandIndirect.md).splitVisibilityMask

## Declaration

```csharp
public ushort splitVisibilityMask;
```

### Description

Indicates which splits that the draw command is visible in.

Unity uses this when it culls shadow map splits simultaneously. A split refers to a shadow cascade in a directional light shadow map or a cube map face in a point light shadow map.  
  
 This is an 8-bit bitfield where a value of `1` indicates that Unity should render the draw command in the split, and a value of `0` indicates that Unity shouldn't render the draw command in the split. The least significant bit corresponds to the first culling split (array index 0) and each successive bit corresponds to the next culling split up until a maximum of six bits.
