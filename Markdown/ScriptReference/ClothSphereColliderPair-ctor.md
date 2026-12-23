---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ClothSphereColliderPair-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ClothSphereColliderPair-ctor.html"
source_sha256: 90572a0cabe809edbe8c212e0527c4a28565d66ad3c36c973cf55b08485604a0
---

# ClothSphereColliderPair Constructor

## Declaration

```csharp
public ClothSphereColliderPair(SphereCollider a);
```

## Declaration

```csharp
public ClothSphereColliderPair(SphereCollider a,
SphereCollider b);
```

### Parameters

| Parameter | Description |
| --- | --- |
| a | The first SphereCollider of a ClothSphereColliderPair. |
| b | The second SphereCollider of a ClothSphereColliderPair. |

### Description

Creates a ClothSphereColliderPair. If only one SphereCollider is given, the ClothSphereColliderPair will define a simple sphere. If two SphereColliders are given, the ClothSphereColliderPair defines a conic capsule shape, composed of the two spheres and the cone connecting the two.
