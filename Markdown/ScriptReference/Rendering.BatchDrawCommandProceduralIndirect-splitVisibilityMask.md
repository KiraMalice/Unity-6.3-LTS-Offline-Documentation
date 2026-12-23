---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-splitVisibilityMask.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchDrawCommandProceduralIndirect-splitVisibilityMask.html"
source_sha256: 59c2d8bb5a11db9ac98e95a3857e96e7d36c27cf7002a06ce799828150895525
---

# [BatchDrawCommandProceduralIndirect](Rendering.BatchDrawCommandProceduralIndirect.md).splitVisibilityMask

## Declaration

```csharp
public ushort splitVisibilityMask;
```

### Description

Indicates which splits that the draw command is visible in.

Unity uses this when it culls shadow map splits simultaneously. A split refers to a shadow cascade in a directional light shadow map or a cube map face in a point light shadow map.  
  
 This is an 8-bit bitfield where a value of `1` indicates that Unity should render the draw command in the split, and a value of `0` indicates that Unity shouldn't render the draw command in the split. The least significant bit corresponds to the first culling split (array index 0) and each successive bit corresponds to the next culling split up until a maximum of six bits.
