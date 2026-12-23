---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRMeshSubsystem-meshDensity.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRMeshSubsystem-meshDensity.html"
source_sha256: 35859d60caec533f9df5ba01659eab18f6bd52be9045e232879e30ccbe8d4c23
---

# [XRMeshSubsystem](XR.XRMeshSubsystem.md).meshDensity

## Declaration

```csharp
public float meshDensity;
```

### Description

Call this function to request a change in the density of the generated Meshes. Unity gives the density level as a value within the range 0.0 to 1.0 and the provider determines how to map that value to their implementation.
Setting this value does not guarantee an immediate change in the density of any currently created Mesh and may only change the density for new or updated Meshes.
