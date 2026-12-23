---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/BoundingSphere-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/BoundingSphere-ctor.html"
source_sha256: efdabb55c8bf0f682cdc81383bc77c08455c7575123dd05ff95dad1270d0e403
---

# BoundingSphere Constructor

## Declaration

```csharp
public BoundingSphere(Vector3 pos,
float rad);
```

## Declaration

```csharp
public BoundingSphere(Vector4 packedSphere);
```

### Parameters

| Parameter | Description |
| --- | --- |
| pos | The center of the sphere. |
| rad | The radius of the sphere. |
| packedSphere | A four-component vector containing the position (packed into the XYZ components) and radius (packed into the W component). |

### Description

Initializes a BoundingSphere.
